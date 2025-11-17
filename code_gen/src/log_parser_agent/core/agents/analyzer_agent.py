"""
分析 Agent：分析日志文件结构，检测模式
"""
import re
import json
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
        
        # 如果启用工具，尝试绑定到LLM
        if self.enable_llm_tools:
            try:
                self.llm_with_tools = llm.bind_tools(self.tools)
                logger.debug("✓ [分析 Agent] LLM工具绑定成功")
            except (NotImplementedError, AttributeError) as e:
                logger.warning(f"⚠️ [分析 Agent] LLM不支持工具绑定: {e}，将禁用工具调用功能")
                self.enable_llm_tools = False
                self.llm_with_tools = llm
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
    
    def split_into_blocks(self, file_path: str) -> Dict[str, Any]:
        """
        将文件拆分为格式块
        
        Args:
            file_path: 文件路径
            
        Returns:
            包含blocks列表的字典，每个块格式：
            {
                "blockType": "KeyValues" | "Table" | "DescriptiveText",
                "content": str,  # 块内容（原始文本）
                "id": int,  # 块ID（全局唯一，从1开始递增，不按section分组）
                "start_line": int,  # 起始行号（1-based）
                "end_line": int,  # 结束行号（1-based）
                "section_metadata": {
                    "section_title": str | None,
                    "section_separator_line": int | None,
                    "section_id": int  # section ID（全局唯一，从1开始递增）
                }
            }
            
        Note:
            - section_id: 全局唯一，从1开始递增（文件开头是section_id=1）
            - block_id: 全局唯一，从1开始递增（不同section的block在同一个计数空间）
        """
        logger.info(f"🔍 [分析 Agent] 开始拆分文件为块: {file_path}")
        
        try:
            # 读取文件所有行
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                all_lines = f.readlines()
            
            # 识别section边界
            lines_text = [line.rstrip("\n\r") for line in all_lines]
            sections_info = analyze_sections(lines_text)
            
            # 构建section映射：行号 -> section信息
            # section_id 全局唯一，从1开始递增
            section_map = {}
            current_section_id = 1  # 从1开始（文件开头是第一个section）
            current_section = {
                "section_title": None,
                "section_separator_line": None,
                "section_id": current_section_id,  # 文件开头是section_id=1
            }
            
            for i, line in enumerate(all_lines, 1):  # 1-based line numbers
                stripped = line.strip()
                
                # 检查是否是section分隔符
                is_separator = False
                section_title = None
                
                if len(stripped) > 10:
                    separator_chars = sum(1 for c in stripped if c in "-=+")
                    if separator_chars >= len(stripped) * 0.5:
                        is_separator = True
                        # 提取section标题
                        title_match = re.search(r"[-=+]{3,}\s*([^-=+]+?)\s*[-=+]{3,}", stripped)
                        if title_match:
                            section_title = title_match.group(1).strip()
                            # 创建新section（section_id递增）
                            current_section_id += 1
                            current_section = {
                                "section_title": section_title,
                                "section_separator_line": i,
                                "section_id": current_section_id,
                            }
                            section_map[i] = current_section
                        else:
                            # 纯分隔符，没有标题，也创建新section
                            current_section_id += 1
                            current_section = {
                                "section_title": None,
                                "section_separator_line": i,
                                "section_id": current_section_id,
                            }
                            section_map[i] = current_section
                
                # 如果不是分隔符，继承当前section
                if not is_separator:
                    section_map[i] = current_section
            
            # 按格式拆分块
            # block_id 全局唯一，从1开始递增（不按section分组）
            blocks = []
            current_block = None
            block_id = 0  # 从0开始，第一次创建块时+1变成1
            
            for i, line in enumerate(all_lines, 1):  # 1-based
                stripped = line.strip()
                
                # 跳过分隔符行
                if len(stripped) > 10:
                    separator_chars = sum(1 for c in stripped if c in "-=+")
                    if separator_chars >= len(stripped) * 0.5:
                        # 如果当前有块，先保存
                        if current_block:
                            current_block["end_line"] = i - 1
                            current_block["content"] = "\n".join(current_block["content_lines"])
                            del current_block["content_lines"]
                            blocks.append(current_block)
                            current_block = None
                        continue
                
                # 检测当前行的格式类型
                line_format = self._detect_line_format(line)
                
                # 获取当前行的section信息（应该总是存在，因为我们已经初始化了section_map）
                section_info = section_map.get(i)
                if section_info is None:
                    # 如果不存在，使用第一个section（文件开头）
                    section_info = {
                        "section_title": None,
                        "section_separator_line": None,
                        "section_id": 1,  # 文件开头是section_id=1
                    }
                
                # 如果格式变化或section变化，创建新块
                if current_block is None:
                    # 创建新块（block_id全局唯一，从1开始递增）
                    block_id += 1
                    current_block = {
                        "blockType": self._format_to_block_type(line_format),
                        "id": block_id,
                        "start_line": i,
                        "end_line": i,
                        "section_metadata": section_info.copy(),
                        "content_lines": [line.rstrip("\n\r")],
                    }
                elif (current_block["blockType"] != self._format_to_block_type(line_format) or
                      current_block["section_metadata"]["section_id"] != section_info["section_id"]):
                    # 格式变化或section变化，保存当前块，创建新块
                    current_block["end_line"] = i - 1
                    current_block["content"] = "\n".join(current_block["content_lines"])
                    del current_block["content_lines"]
                    blocks.append(current_block)
                    
                    # 创建新块（block_id全局唯一，继续递增）
                    block_id += 1
                    current_block = {
                        "blockType": self._format_to_block_type(line_format),
                        "id": block_id,
                        "start_line": i,
                        "end_line": i,
                        "section_metadata": section_info.copy(),
                        "content_lines": [line.rstrip("\n\r")],
                    }
                else:
                    # 格式相同，继续添加到当前块
                    current_block["content_lines"].append(line.rstrip("\n\r"))
                    current_block["end_line"] = i
            
            # 保存最后一个块
            if current_block:
                current_block["content"] = "\n".join(current_block["content_lines"])
                del current_block["content_lines"]
                blocks.append(current_block)
            
            logger.info(f"✓ [分析 Agent] 文件拆分为 {len(blocks)} 个块")
            
            return {
                "blocks": blocks,
                "total_blocks": len(blocks),
                "file_path": file_path,
            }
            
        except Exception as e:
            logger.error(f"❌ [分析 Agent] 块拆分失败: {e}", exc_info=True)
            raise
    
    def _detect_line_format(self, line: str) -> str:
        """
        检测单行的格式类型
        
        Args:
            line: 文件行
            
        Returns:
            格式类型: "key_value", "tabular", "description"
        """
        stripped = line.strip()
        
        # 跳过空行和分隔符
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            return "description"
        
        # 检测键值对（优先）
        kv_pattern1 = re.compile(r'^[^\s:]+[:\s]+[:\s]+.*$')  # key: value
        kv_pattern2 = re.compile(r'^[^\s=]+\s*=\s*.+$')  # key=value
        kv_matches = len(re.findall(r"[A-Za-z_][A-Za-z0-9_]*\s*[:=]\s*", stripped))
        
        if kv_matches > 0:
            # 检查是否是表格行（包含|分隔符）
            if '|' in stripped and stripped.count('|') >= 2:
                # 如果包含键值对特征和表格特征，优先判断为键值对
                # 但需要检查冒号前是否有字母（键的特征）
                colon_pos = stripped.find(":")
                if colon_pos > 0:
                    before_colon = stripped[:colon_pos].strip()
                    if re.search(r"[A-Za-z_][A-Za-z0-9_]*\s*$", before_colon):
                        return "key_value"
            else:
                return "key_value"
        
        # 检测表格
        table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')  # 至少两个|
        if table_row_pattern.match(stripped):
            return "tabular"
        
        # 检测其他表格分隔符（制表符、逗号等）
        separators = ["\t", ",", ";"]
        for sep in separators:
            parts = stripped.split(sep)
            if len(parts) >= 3:
                # 检查是否所有部分都有内容
                if all(len(p.strip()) > 0 for p in parts[:3]):
                    return "tabular"
        
        # 默认描述性文本
        return "description"
    
    def _format_to_block_type(self, format_type: str) -> str:
        """
        将格式类型转换为blockType
        
        Args:
            format_type: 格式类型 ("key_value", "tabular", "description")
            
        Returns:
            blockType: "KeyValues", "Table", "DescriptiveText"
        """
        mapping = {
            "key_value": "KeyValues",
            "tabular": "Table",
            "description": "DescriptiveText",
        }
        return mapping.get(format_type, "DescriptiveText")

