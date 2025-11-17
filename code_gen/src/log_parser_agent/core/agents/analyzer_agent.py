"""
分析 Agent：分析日志文件结构，检测模式
"""
from typing import Dict, Any, Optional
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.language_models import BaseChatModel
from langchain_core.tools import StructuredTool

from ..tools import (
    analyze_file_structure,
    generate_analysis_summary,
    detect_pattern_type,
    extract_key_value_pairs,
    extract_tabular_structure,
    extract_hierarchical_structure,
    analyze_sections,
    create_analyzer_tools,
)
from ..tools.table_detector import classify_file_format  # type: ignore[attr-defined]
from ..utils.logger import get_logger
import json

logger = get_logger(__name__)


class AnalyzerAgent:
    """分析 Agent - 使用LangChain Tool机制"""
    
    def __init__(self, llm: BaseChatModel, enable_llm_tools: bool = True):
        """
        初始化分析 Agent
        
        Args:
            llm: 语言模型实例
            enable_llm_tools: 是否启用LLM工具调用（默认True）
        """
        self.llm = llm
        self.enable_llm_tools = enable_llm_tools
        
        # 创建工具列表
        self.tools = create_analyzer_tools()
        
        # 创建工具字典（用于工具调用）
        self.tool_map = {tool.name: tool for tool in self.tools}
        
        # 如果启用工具，绑定到LLM
        if self.enable_llm_tools:
            self.llm_with_tools = llm.bind_tools(self.tools)
        else:
            self.llm_with_tools = llm
    
    def analyze(self, file_path: str) -> Dict[str, Any]:
        """
        分析日志文件
        
        Args:
            file_path: 文件路径
            
        Returns:
            分析结果
        """
        # 使用工具进行基础分析
        file_analysis = analyze_file_structure(file_path)
        
        # 优先使用工具检测格式（确定性方法）
        format_type = "unknown"
        confidence = 0.0
        
        try:
            format_type, confidence = classify_file_format(file_path)
            logger.info(f"✓ [分析 Agent] 工具检测格式: {format_type} (置信度: {confidence:.2f})")
            
            # 将format_type映射到pattern_type
            format_to_pattern = {
                "tabular": "tabular",
                "key_value": "key_value",
                "description": "descriptive",
                "mixed": "mixed",
            }
            pattern_type = format_to_pattern.get(format_type, "unknown")
        except Exception as e:
            logger.warning(f"⚠️ [分析 Agent] 工具检测失败: {e}，使用备用方法")
            # 备用方法：使用模式检测工具
            lines = file_analysis.get("sample_lines", [])
            pattern_type = detect_pattern_type(lines)
            # 将pattern_type映射回format_type（用于路由）
            pattern_to_format = {
                "key_value": "key_value",
                "tabular": "tabular",
                "descriptive": "description",
                "hierarchical": "key_value",
                "mixed": "unknown"
            }
            format_type = pattern_to_format.get(pattern_type, "unknown")
            confidence = 0.7  # 使用模式检测的置信度
        
        pattern_info: Dict[str, Any] = {
            "pattern_type": pattern_type,
        }
        
        # 使用工具获取详细信息
        lines = file_analysis.get("sample_lines", [])
        
        # 根据模式类型提取详细信息
        if pattern_type == "key_value":
            pattern_info["key_value_pairs"] = extract_key_value_pairs(lines)[:10]
        elif pattern_type == "tabular":
            pattern_info["tabular_info"] = extract_tabular_structure(lines)
        elif pattern_type == "hierarchical":
            pattern_info["hierarchical_info"] = extract_hierarchical_structure(lines)
        
        pattern_info["sections"] = analyze_sections(lines)
        
        # 使用 LLM 进行高级分析（支持工具调用）
        llm_analysis = self._llm_analyze(file_analysis, pattern_info, file_path)
        
        # 执行路由决策（合并RouterAgent的功能）
        routing = self._determine_routing(pattern_type, format_type, confidence, file_analysis)
        
        return {
            "file_analysis": file_analysis,
            "pattern_info": pattern_info,
            "llm_analysis": llm_analysis,
            "summary": generate_analysis_summary(file_analysis),
            # 新增：路由信息（合并RouterAgent的输出）
            "routing": routing,
        }
    
    def _llm_analyze(self, file_analysis: Dict[str, Any], pattern_info: Dict[str, Any], file_path: str) -> Dict[str, Any]:
        """使用 LLM 进行高级分析（支持工具调用）"""
        import time
        
        system_prompt = """你是一个日志文件分析专家。你的任务是分析日志文件的结构和模式，提供深入的分析见解。

分析结果应该包括：
1. 文件的主要结构特征
2. 数据组织的模式（键值对、表格、层次结构等）
3. 建议的解析策略
4. 需要注意的特殊情况或边界情况

你可以使用提供的工具来获取更多信息。如果需要重新分析文件结构、提取更多样本或验证某些假设，可以调用相应的工具。

请以JSON格式返回分析结果。"""

        # 优化：减少发送的数据量
        # 只发送关键信息，不发送所有sample_lines
        file_analysis_summary = {
            "file_path": file_analysis.get("file_path"),
            "total_lines": file_analysis.get("total_lines"),
            "delimiters": file_analysis.get("delimiters"),
            "patterns": file_analysis.get("patterns"),
            "sample_lines_count": len(file_analysis.get("sample_lines", [])),
            "sample_lines_preview": file_analysis.get("sample_lines", [])[:20],  # 只发送前20行
        }
        
        user_prompt = f"""请分析以下日志文件信息：

文件分析结果：
{file_analysis_summary}

模式信息：
{pattern_info}

如果需要更多信息，可以使用提供的工具。例如：
- 如果需要重新分析文件结构，可以调用 analyze_file_structure
- 如果需要提取更多键值对样本，可以调用 extract_key_value_pairs
- 如果需要分析区块信息，可以调用 analyze_sections

请提供详细的分析报告和建议的解析策略。"""

        try:
            # 诊断：计算 token 数量（如果可用）
            try:
                from ..utils.token_counter import count_tokens
                prompt_tokens = count_tokens(system_prompt + user_prompt)
                logger.debug(f"📊 [Token统计] 分析阶段发送约 {prompt_tokens:,} tokens")
            except Exception:
                pass
            
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
            
            start_time = time.time()
            
            # 使用带工具的LLM
            response = self.llm_with_tools.invoke(messages)
            
            # 处理工具调用（如果有）
            max_iterations = 5  # 最多5次工具调用迭代
            iteration = 0
            
            # 检查是否有工具调用
            tool_calls = getattr(response, 'tool_calls', []) or []
            
            while iteration < max_iterations and tool_calls:
                iteration += 1
                logger.debug(f"🔧 [分析 Agent] LLM请求调用工具 (迭代 {iteration}/{max_iterations})")
                
                # 执行工具调用
                for tool_call in response.tool_calls:
                    tool_name = tool_call.get("name", "")
                    tool_args = tool_call.get("args", {})
                    
                    logger.info(f"🔧 [分析 Agent] 调用工具: {tool_name} with args: {tool_args}")
                    
                    if tool_name in self.tool_map:
                        try:
                            tool_result = self.tool_map[tool_name].invoke(tool_args)
                            # 将结果转换为字符串
                            if isinstance(tool_result, dict):
                                tool_result_str = json.dumps(tool_result, ensure_ascii=False, indent=2)
                            else:
                                tool_result_str = str(tool_result)
                            
                            # 添加工具消息
                            messages.append(ToolMessage(
                                content=tool_result_str,
                                tool_call_id=tool_call.get("id", "")
                            ))
                            logger.debug(f"✓ [分析 Agent] 工具 {tool_name} 执行成功")
                        except Exception as e:
                            error_msg = f"工具调用失败: {str(e)}"
                            messages.append(ToolMessage(
                                content=error_msg,
                                tool_call_id=tool_call.get("id", "")
                            ))
                            logger.warning(f"⚠️ [分析 Agent] 工具 {tool_name} 执行失败: {e}")
                    else:
                        error_msg = f"未知工具: {tool_name}"
                        messages.append(ToolMessage(
                            content=error_msg,
                            tool_call_id=tool_call.get("id", "")
                        ))
                        logger.warning(f"⚠️ [分析 Agent] {error_msg}")
                
                # 继续对话
                messages.append(response)
                response = self.llm_with_tools.invoke(messages)
                tool_calls = getattr(response, 'tool_calls', []) or []
            
            elapsed_time = time.time() - start_time
            logger.debug(f"⏱️  [性能] 分析阶段LLM调用耗时: {elapsed_time:.2f}秒 (工具调用迭代: {iteration})")
            
            return {
                "analysis": response.content if hasattr(response, 'content') else str(response),
                "success": True,
                "tool_calls_count": iteration,
            }
        except Exception as e:
            logger.error(f"❌ [分析 Agent] LLM分析失败: {e}", exc_info=True)
            return {
                "error": str(e),
                "success": False,
            }
    
    def _determine_routing(self, pattern_type: str, format_type: str, confidence: float, file_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """
        确定路由决策（合并RouterAgent的功能）
        
        Args:
            pattern_type: 模式类型（key_value/tabular/descriptive/hierarchical/mixed）
            format_type: 格式类型（tabular/key_value/description/mixed）
            confidence: 格式检测置信度
            file_analysis: 文件分析结果
            
        Returns:
            路由结果字典
        """
        # 将pattern_type映射到format_type（如果format_type为unknown）
        if format_type == "unknown" or confidence < 0.6:
            pattern_to_format = {
                "key_value": "key_value",
                "tabular": "tabular",
                "descriptive": "description",
                "hierarchical": "key_value",  # 层次结构通常用KV Agent处理
                "mixed": "unknown"
            }
            format_type = pattern_to_format.get(pattern_type, "unknown")
            # 如果使用pattern_type映射，置信度降低
            if confidence < 0.6:
                confidence = 0.7  # 使用分析结果的置信度
        
        # 根据格式类型确定推荐的Agent
        agent_type = self._get_agent_for_format(format_type)
        
        # 计算最终置信度
        final_confidence = self._calculate_routing_confidence(format_type, confidence, file_analysis)
        
        routing_result = {
            "format_type": format_type,
            "agent_type": agent_type,
            "confidence": final_confidence,
            "based_on_tool": confidence >= 0.6,
            "based_on_analysis": confidence < 0.6,
        }
        
        logger.info(f"✓ [分析 Agent] 路由决策: {format_type} -> {agent_type} (置信度: {final_confidence:.2f})")
        
        return routing_result
    
    def _get_agent_for_format(self, format_type: str) -> str:
        """
        根据格式类型获取对应的Agent
        
        Args:
            format_type: 格式类型
            
        Returns:
            Agent类型名称
        """
        agent_mapping = {
            "tabular": "tabular_agent",
            "key_value": "kv_agent",
            "description": "description_agent",
            "unknown": "tabular_agent"  # 默认使用表格Agent（更通用）
        }
        
        return agent_mapping.get(format_type, "tabular_agent")
    
    def _calculate_routing_confidence(self, format_type: str, base_confidence: float, file_analysis: Dict[str, Any]) -> float:
        """
        计算路由决策的置信度
        
        Args:
            format_type: 格式类型
            base_confidence: 基础置信度（来自工具检测）
            file_analysis: 文件分析结果
            
        Returns:
            置信度分数 (0.0-1.0)
        """
        if format_type == "unknown":
            return 0.0
        
        # 如果基础置信度已经很高，直接使用
        if base_confidence >= 0.8:
            return base_confidence
        
        # 根据文件特征调整置信度
        lines = file_analysis.get("sample_lines", [])
        if not lines:
            return base_confidence
        
        # 根据格式类型检查特征
        if format_type == "tabular":
            # 检查表格特征
            table_chars = sum(1 for line in lines[:50] for char in ['+', '-', '|'] if char in line)
            feature_score = min(table_chars / 100, 1.0)
        elif format_type == "key_value":
            # 检查键值对特征
            kv_pairs = sum(1 for line in lines[:50] if ': ' in line or ' = ' in line)
            feature_score = min(kv_pairs / 20, 1.0)
        else:
            feature_score = 0.6
        
        # 综合基础置信度和特征分数
        final_confidence = (base_confidence * 0.6 + feature_score * 0.4)
        return min(final_confidence, 1.0)

