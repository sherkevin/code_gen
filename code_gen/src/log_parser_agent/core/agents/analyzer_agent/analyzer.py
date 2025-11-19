"""
分析 Agent：分析日志文件结构，检测模式
"""
import re
import json
from pathlib import Path
from typing import Dict, Any, Optional
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.language_models import BaseChatModel
from langchain_core.tools import StructuredTool

from ...tools import (
    analyze_file_structure,
    generate_analysis_summary,
    detect_pattern_type,
    extract_key_value_pairs,
    extract_tabular_structure,
    extract_hierarchical_structure,
    analyze_sections,
    create_analyzer_tools,
)
from ...tools.table_detector import classify_file_format  # type: ignore[attr-defined]
from ...utils.logger import get_logger
from .critic import AnalyzerCritic

logger = get_logger(__name__)


def _load_input_guide() -> str:
    """加载分析智能体的输入格式指南"""
    try:
        # 从templates/agents/analyzer/input.md加载
        current_file = Path(__file__).resolve()
        # 从 agents/analyzer_agent/__init__.py 到 templates/agents/analyzer/input.md
        # agents/analyzer_agent/__init__.py -> agents/ -> core/ -> templates/agents/analyzer/input.md
        # analyzer_agent/__init__.py 在 core/agents/analyzer_agent/ 目录下，向上三级到 core/，然后加上 templates/agents/analyzer/input.md
        guide_path = current_file.parent.parent.parent / "templates" / "agents" / "analyzer" / "input.md"
        if guide_path.exists():
            return guide_path.read_text(encoding="utf-8")
        else:
            logger.warning(f"未找到输入格式指南: {guide_path}")
            return ""
    except Exception as e:
        logger.warning(f"加载输入格式指南失败: {e}")
        return ""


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
        
        # 初始化评判器
        self.critic = AnalyzerCritic()
    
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
        
        # 加载输入格式指南
        input_guide = _load_input_guide()
        
        system_prompt = f"""你是一个日志文件分析专家。你的任务是分析日志文件的结构和模式，提供深入的分析见解。

## 输入格式规范

{input_guide}

## 分析任务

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
                from ...utils.token_counter import count_tokens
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
            
            # 识别section边界（优化：识别天然的section分割线）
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
            
            # 优化：识别天然的section分割线（由+和-组成的水平线）
            # 格式：+-------------------------------+----------------+...
            # **重要**：排除表格内的分隔线（包含|字符的行，如+======+，这是表格表头和数据的分隔）
            section_separator_pattern = re.compile(r'^\+[-=]{10,}(\+[-=]{10,})*\+?\s*$')
            
            for i, line in enumerate(all_lines, 1):  # 1-based line numbers
                stripped = line.strip()
                
                # 检查是否是section分隔符
                is_separator = False
                section_title = None
                
                # **关键修复**：如果包含|字符，这是表格分隔线，不是section分隔符
                # 表格分隔线（如+======+）不应该创建新的section
                if '|' in stripped:
                    # 这是表格的一部分，不是section分隔符
                    is_separator = False
                # 优先检查是否是天然的section分割线（+---+格式，但不包含|）
                elif section_separator_pattern.match(stripped):
                    is_separator = True
                    # 创建新section（section_id递增）
                    current_section_id += 1
                    current_section = {
                        "section_title": None,
                        "section_separator_line": i,
                        "section_id": current_section_id,
                    }
                    section_map[i] = current_section
                elif len(stripped) > 10:
                    # 检查其他类型的分隔符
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
            
            # 执行块拆分（带评判器循环）
            max_iterations = 3
            threshold_score = 80
            best_result: Optional[Dict[str, Any]] = None
            best_score = 0
            blocks_result: Optional[Dict[str, Any]] = None
            
            for iteration in range(max_iterations):
                logger.info(f"🔄 [分析 Agent] 块拆分迭代 {iteration + 1}/{max_iterations}")
                
                # 执行块拆分
                blocks_result = self._perform_block_splitting(file_path, all_lines, section_map)
                
                # 调用评判器评估
                evaluation = self.critic.evaluate(blocks_result, file_path=file_path)
                score = evaluation.get("score", 0)
                suggestions = evaluation.get("suggestions", [])
                
                logger.info(f"📊 [分析 Agent] 评判器评分: {score}/100")
                if suggestions:
                    logger.info(f"💡 [分析 Agent] 改进建议: {suggestions}")
                
                # 记录最佳结果
                if score > best_score:
                    best_score = score
                    best_result = blocks_result
                
                # 如果评分达到阈值，停止迭代
                if score >= threshold_score:
                    logger.info(f"✓ [分析 Agent] 评分达到阈值 ({threshold_score})，停止迭代")
                    final_result = best_result if best_result else blocks_result
                    # 确保生成split_block函数
                    split_block_code = self._generate_split_block_function(final_result, file_path)
                    if not split_block_code or not split_block_code.strip():
                        raise ValueError("split_block函数代码生成失败：返回为空")
                    final_result["split_block_code"] = split_block_code
                    return final_result
                
                # 如果还有迭代次数，根据建议调整（目前占位实现，不实际调整）
                if iteration < max_iterations - 1:
                    logger.info(f"⚠️ [分析 Agent] 评分未达阈值，将根据建议调整后重新拆分")
                    # TODO: 根据suggestions调整拆分逻辑
            
            # 达到最大迭代次数，返回最佳结果
            logger.info(f"⚠️ [分析 Agent] 达到最大迭代次数 ({max_iterations})，返回最佳结果 (评分: {best_score})")
            final_result = best_result if best_result else (blocks_result or {"blocks": [], "total_blocks": 0, "file_path": file_path})
            
            # 生成split_block函数（必须成功）
            split_block_code = self._generate_split_block_function(final_result, file_path)
            
            # 验证split_block_code不为空
            if not split_block_code or not split_block_code.strip():
                error_msg = "split_block函数代码生成失败：返回为空。这是严重错误，无法继续处理。"
                logger.error(f"❌ [分析 Agent] {error_msg}")
                raise ValueError(error_msg)
            
            # 将split_block_code添加到返回结果中
            final_result["split_block_code"] = split_block_code
            
            logger.info(f"✓ [分析 Agent] split_block函数已成功生成，代码长度: {len(split_block_code)} 字符")
            
            return final_result
            
        except Exception as e:
            logger.error(f"❌ [分析 Agent] 块拆分失败: {e}", exc_info=True)
            raise
    
    def _perform_block_splitting(self, file_path: str, all_lines: list, section_map: dict) -> Dict[str, Any]:
        """
        执行实际的块拆分逻辑（内部方法，用于迭代优化）
        
        Args:
            file_path: 文件路径
            all_lines: 文件所有行
            section_map: section映射
            
        Returns:
            包含blocks列表的字典
        """
        # 按格式拆分块
        # block_id 全局唯一，从1开始递增（不按section分组）
        blocks = []
        current_block = None
        block_id = 0  # 从0开始，第一次创建块时+1变成1
        
        in_table = False
        table_start_line = None

        for i, line in enumerate(all_lines, 1):  # 1-based
            stripped = line.strip()
            
            # 检测当前行的格式类型
            line_format = self._detect_line_format(line)
            
            # 表格状态机检测
            if not in_table:
                # 检查是否是表格开始边界
                is_boundary = (stripped.startswith('+') and stripped.endswith('+') and
                              '|' not in stripped and len(stripped) > 20)
                if is_boundary:
                    # 开始新表格块
                    if current_block:
                        # 保存前一个块
                        current_block["end_line"] = i - 1
                        if "content_lines" in current_block:
                            current_block["content"] = "\n".join(current_block["content_lines"])
                            del current_block["content_lines"]
                        blocks.append(current_block)
                        current_block = None
                    
                    block_id += 1
                    current_block = {
                        "blockType": "Table",
                        "id": block_id,
                        "start_line": i,
                        "end_line": i,
                        "section_metadata": section_map.get(i, {"section_id": 1}),
                        "content_lines": [line.rstrip("\n\r")],
                    }
                    in_table = True
                    table_start_line = i
                    continue
            else:
                # 如果已经在表格中，检查是否结束
                # 结束条件：非表格行（不包含|且不以+-=开始的行），或文件结束
                is_table_line = (line_format == "tabular" or
                                stripped.startswith(("+", "-", "=")) or
                                '|' in stripped)
                if not is_table_line and stripped:  # 非空非表格行
                    # 结束表格块
                    if current_block:
                        current_block["end_line"] = i - 1
                        current_block["content"] = "\n".join(current_block["content_lines"])
                        del current_block["content_lines"]
                        blocks.append(current_block)
                    in_table = False
                    table_start_line = None
                    # 继续处理当前行（作为新块的开始）
                else:
                    # 继续添加到表格块
                    if current_block:
                        current_block["content_lines"].append(line.rstrip("\n\r"))
                        current_block["end_line"] = i
                    continue
        
            # 获取当前行的section信息
            section_info = section_map.get(i)
            if section_info is None:
                section_info = {
                    "section_title": None,
                    "section_separator_line": None,
                    "section_id": 1,
                }
            
            # 特殊处理：标题行合并（如果适用）
            is_title_line = False
            if line_format == "description" and stripped.endswith(":"):
                if i < len(all_lines):
                    next_line = all_lines[i].strip()
                    next_format = self._detect_line_format(next_line)
                    if next_format == "key_value":
                        is_title_line = True
                        line_format = "key_value"
            
            should_split = False
            if current_block is None:
                should_split = False
            elif current_block["blockType"] != self._format_to_block_type(line_format):
                if (current_block["blockType"] == "KeyValues" and 
                    is_title_line and 
                    line_format == "key_value"):
                    should_split = False
                else:
                    should_split = True
            elif current_block.get("section_id", 1) != section_info.get("section_id", 1):
                if (current_block["blockType"] == "Table" and 
                    line_format == "tabular"):
                    should_split = False
                else:
                    should_split = True
            else:
                should_split = False
            
            # 如果不在表格中，处理普通块
            if not in_table:
                if current_block is None:
                    block_id += 1
                    block_type = self._format_to_block_type(line_format)
                    if block_type == "KeyValues":
                        handler_func = "process_keyvalues_block"
                    elif block_type == "Table":
                        handler_func = "process_table_block"
                    else:
                        handler_func = "process_descriptivetext_block"
                    current_block = {
                        "id": block_id,
                        "start_line": i,
                        "end_line": i,
                        "blockType": block_type,
                        "handler_func": handler_func,
                        "section_id": section_info.get("section_id", 1),
                        "content": line.rstrip("\n\r"),
                    }
                elif should_split:
                    current_block["end_line"] = i - 1
                    blocks.append(current_block)
                    current_block = None
                    block_id += 1
                    block_type = self._format_to_block_type(line_format)
                    if block_type == "KeyValues":
                        handler_func = "process_keyvalues_block"
                    elif block_type == "Table":
                        handler_func = "process_table_block"
                    else:
                        handler_func = "process_descriptivetext_block"
                    current_block = {
                        "id": block_id,
                        "start_line": i,
                        "end_line": i,
                        "blockType": block_type,
                        "handler_func": handler_func,
                        "section_id": section_info.get("section_id", 1),
                        "content": line.rstrip("\n\r"),
                    }
                else:
                    current_block["end_line"] = i
                    current_block["content"] += "\n" + line.rstrip("\n\r")
        
        # 保存最后一个块（如果是表格状态，结束它）
        if current_block and in_table:
            # 结束表格块
            current_block["end_line"] = len(all_lines)
            current_block["content"] = "\n".join(current_block["content_lines"])
            del current_block["content_lines"]
            blocks.append(current_block)
        elif current_block:
            if "content_lines" in current_block:
                current_block["content"] = "\n".join(current_block["content_lines"])
                del current_block["content_lines"]
            blocks.append(current_block)
        
        # 后处理：标题合并（短 DescriptiveText + Table → title）
        blocks = self._post_process_blocks(blocks)
        
        return {
            "blocks": blocks,
            "total_blocks": len(blocks),
            "file_path": file_path,
        }
    
    def _detect_line_format(self, line: str) -> str:
        """
        检测单行的格式类型
        
        Args:
            line: 文件行
            
        Returns:
            格式类型: "key_value", "tabular", "description"
        """
        stripped = line.strip()
        
        # 跳过空行
        if not stripped:
            return "description"
        
        # **关键区分**：section分割线 vs 表格边框
        # Section分割线：不包含|字符（如 -------- title --------）
        # 表格边框：包含|字符（如 +------+--------+...）
        # 但需要注意：包含|的行不一定是表格，需要结合上下文判断
        
        # 优先检测：如果包含|字符，可能是表格的一部分
        # 但需要排除section分割线（section分割线不包含|）
        if '|' in stripped:
            # 如果包含|字符，且包含+或-或=，这可能是表格的一部分
            # 但最终判断需要结合上下文（在块拆分时判断前后是否有表格行）
            if ('+' in stripped or '-' in stripped or '=' in stripped) and stripped.count('|') >= 2:
                return "tabular"
            # 如果包含至少两个|，也是表格行
            elif stripped.count('|') >= 2:
                return "tabular"
        
        # 检测表格分隔线（=分隔线，包含|字符）
        # 这种行应该被识别为表格的一部分，而不是description
        if stripped.startswith(("+", "-", "=")) and '|' in stripped:
            # 检查是否是表格分隔线（包含=和|）
            if stripped.count('=') >= len(stripped) * 0.3 and stripped.count('|') >= 2:
                return "tabular"  # 表格分隔线是表格的一部分
        
        # **Section分割线**：不包含|字符的纯分隔符
        # 这些是section分割线，不是表格的一部分
        if stripped.startswith(("+", "-", "=", "#")) and '|' not in stripped:
            return "description"
        
        # 检测键值对（优先）
        # 改进的键值对检测：支持更灵活的键名格式（包括方括号、空格等）
        # 模式1: key: value 或 key : value（冒号前后可能有空格）
        # 模式2: key=value
        colon_pos = stripped.find(":")
        equal_pos = stripped.find("=")
        
        # 检测冒号分隔的键值对
        if colon_pos > 0:
            before_colon = stripped[:colon_pos].strip()
            after_colon = stripped[colon_pos+1:].strip()
            
            # 键名应该包含至少一个字母或数字，不能为空
            # 值应该非空（否则只是标题行）
            if len(before_colon) > 0 and len(after_colon) > 0:
                # 检查键名是否包含字母或数字（允许方括号、空格等特殊字符）
                if re.search(r"[A-Za-z0-9]", before_colon):
                    # 检查是否是表格行（包含|分隔符）
                    if '|' in stripped and stripped.count('|') >= 2:
                        # 表格中的键值对，优先判断为键值对
                        return "key_value"
                    else:
                        return "key_value"
        
        # 检测等号分隔的键值对
        if equal_pos > 0:
            before_equal = stripped[:equal_pos].strip()
            after_equal = stripped[equal_pos+1:].strip()
            
            if len(before_equal) > 0 and len(after_equal) > 0:
                if re.search(r"[A-Za-z0-9]", before_equal):
                    return "key_value"
        
        # 检测表格（兜底：如果前面没有匹配，但包含|，也是表格）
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
    
    def _post_process_blocks_with_llm(self, blocks: list, file_path: str) -> list:
        """
        使用LLM分析块拆分结果，识别结构模式并进行优化
        
        本方法使用LLM来识别文件的结构模式（而非硬编码规则），从而：
        1. 识别是否需要合并相邻块（如标题+表格、表头+数据）
        2. 识别是否需要过滤空块
        3. 识别块之间的关系（如标题应该作为哪个块的title）
        
        这样生成的规则适用于该类文件，而非针对特定文件类型硬编码。
        
        Args:
            blocks: 原始块列表
            file_path: 文件路径（用于LLM分析）
            
        Returns:
            优化后的块列表
        """
        if not blocks:
            return blocks
        
        # 首先进行简单的通用优化：过滤空块（这是通用的，不依赖文件类型）
        filtered_blocks = []
        for block in blocks:
            if (block["blockType"] == "DescriptiveText" and 
                not block["content"].strip()):
                # 跳过空块（通用规则）
                continue
            filtered_blocks.append(block)
        
        # 如果块数量很少，可能不需要LLM优化
        if len(filtered_blocks) <= 2:
            # 重新分配block_id
            for idx, block in enumerate(filtered_blocks, 1):
                block["id"] = idx
            return filtered_blocks
        
        # 使用LLM分析块结构，识别优化机会
        try:
            # 构建块摘要（用于LLM分析，不包含完整content以节省token）
            blocks_summary = []
            for block in filtered_blocks:
                block_summary = {
                    "id": block["id"],
                    "blockType": block["blockType"],
                    "start_line": block["start_line"],
                    "end_line": block["end_line"],
                    "content_preview": block["content"][:200] if len(block["content"]) > 200 else block["content"],  # 只取前200字符
                    "content_length": len(block["content"]),
                    "line_count": block["end_line"] - block["start_line"] + 1,
                }
                blocks_summary.append(block_summary)
            
            # 构建LLM prompt，让LLM识别结构模式
            system_prompt = """你是一个文件结构分析专家。你的任务是分析块拆分结果，识别结构模式，并提供优化建议。

分析原则：
1. **基于结构特征，不依赖关键词**：通过分析块的结构特征（如行数、内容长度、相邻关系等）来识别模式
2. **识别通用模式**：识别适用于该类文件的通用结构模式，而非针对特定内容的规则
3. **优化建议**：提供具体的优化建议，如哪些块应该合并、哪些块应该提取标题等

请分析块拆分结果，识别以下结构模式：
- 标题模式：如果DescriptiveText块紧接Table块，且DescriptiveText块具有标题的结构特征（如短文本、单行或几行），应提取为Table的title
- 表格合并模式：如果相邻的Table块，前一个只有表头结构，后一个有数据行结构，应合并为一个完整表格
- 其他结构模式：识别其他需要优化的结构模式

请以JSON格式返回优化建议：
{
    "optimizations": [
        {
            "type": "merge_title" | "merge_tables" | "filter_empty" | "other",
            "description": "优化描述",
            "block_ids": [1, 2],  // 涉及的块ID
            "action": "具体操作说明"
        }
    ]
}"""

            user_prompt = f"""请分析以下块拆分结果，识别结构模式并提供优化建议：

块拆分结果：
{json.dumps(blocks_summary, ensure_ascii=False, indent=2)}

请基于结构特征（而非关键词）识别优化机会，返回JSON格式的优化建议。"""

            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
            
            response = self.llm.invoke(messages)
            response_text = response.content if hasattr(response, 'content') else str(response)
            
            # 解析LLM返回的优化建议
            try:
                # 尝试提取JSON
                import re
                response_str = str(response_text)  # 确保是字符串
                json_match = re.search(r'\{.*\}', response_str, re.DOTALL)
                if json_match:
                    optimizations = json.loads(json_match.group())
                else:
                    logger.warning("⚠️ [分析 Agent] LLM未返回有效的JSON格式，跳过优化")
                    return self._apply_simple_optimizations(filtered_blocks)
                
                # 应用优化建议
                optimized_blocks = self._apply_llm_optimizations(filtered_blocks, optimizations)
                
                logger.info(f"✓ [分析 Agent] LLM优化完成，应用了 {len(optimizations.get('optimizations', []))} 个优化建议")
                return optimized_blocks
                
            except (json.JSONDecodeError, KeyError) as e:
                logger.warning(f"⚠️ [分析 Agent] 解析LLM优化建议失败: {e}，使用简单优化")
                return self._apply_simple_optimizations(filtered_blocks)
                
        except Exception as e:
            logger.warning(f"⚠️ [分析 Agent] LLM优化失败: {e}，使用简单优化")
            return self._apply_simple_optimizations(filtered_blocks)
    
    def _apply_llm_optimizations(self, blocks: list, optimizations: Dict[str, Any]) -> list:
        """
        应用LLM返回的优化建议
        
        Args:
            blocks: 块列表
            optimizations: LLM返回的优化建议
            
        Returns:
            优化后的块列表
        """
        optimized_blocks = []
        processed_ids = set()
        
        opt_list = optimizations.get("optimizations", [])
        
        # 按优化类型分组处理
        for opt in opt_list:
            opt_type = opt.get("type", "")
            block_ids = opt.get("block_ids", [])
            
            if opt_type == "merge_title":
                # 合并标题：将DescriptiveText块的标题提取到Table块
                if len(block_ids) >= 2:
                    desc_id = block_ids[0]
                    table_id = block_ids[1]
                    
                    desc_block = next((b for b in blocks if b["id"] == desc_id), None)
                    table_block = next((b for b in blocks if b["id"] == table_id), None)
                    
                    if desc_block and table_block and desc_block["blockType"] == "DescriptiveText" and table_block["blockType"] == "Table":
                        # 提取标题（取最后一行非空文本）
                        content_lines = desc_block["content"].strip().split("\n")
                        non_empty_lines = [line.strip() for line in content_lines if line.strip()]
                        title = non_empty_lines[-1] if non_empty_lines else None
                        
                        if title:
                            table_block = table_block.copy()
                            table_block["title"] = title
                            table_block["start_line"] = desc_block["start_line"]
                            processed_ids.add(desc_id)
                            processed_ids.add(table_id)
                            optimized_blocks.append(table_block)
            
            elif opt_type == "merge_tables":
                # 合并表格块
                if len(block_ids) >= 2:
                    table_blocks = [b for b in blocks if b["id"] in block_ids and b["blockType"] == "Table"]
                    if len(table_blocks) == len(block_ids):
                        # 合并所有表格块
                        merged_block = table_blocks[0].copy()
                        for tb in table_blocks[1:]:
                            merged_block["content"] = merged_block["content"] + "\n" + tb["content"]
                            merged_block["end_line"] = tb["end_line"]
                            if "title" in tb:
                                merged_block["title"] = tb.get("title")
                        
                        for bid in block_ids:
                            processed_ids.add(bid)
                        optimized_blocks.append(merged_block)
        
        # 添加未处理的块
        for block in blocks:
            if block["id"] not in processed_ids:
                optimized_blocks.append(block)
        
        # 按start_line排序
        optimized_blocks.sort(key=lambda x: x["start_line"])
        
        # 重新分配block_id
        for idx, block in enumerate(optimized_blocks, 1):
            block["id"] = idx
        
        return optimized_blocks
    
    def _post_process_blocks(self, blocks: list) -> list:
        """
        后处理块拆分结果，基于规则进行优化（标题合并 + 空块过滤）
        
        优化规则（基于结构特征，不依赖关键词）：
        1. 过滤空的DescriptiveText块（只有空白字符）
        2. 如果DescriptiveText块紧接Table块，且DescriptiveText块是短文本（1-3行，每行不超过100字符），
           提取为Table的title并合并到Table块
        
        Args:
            blocks: 原始块列表
            
        Returns:
            优化后的块列表
        """
        if not blocks:
            return blocks
        
        optimized_blocks = []
        i = 0
        
        while i < len(blocks):
            current_block = blocks[i]
            
            # 规则1：过滤空的DescriptiveText块（只有空白字符）
            if (current_block["blockType"] == "DescriptiveText" and 
                not current_block.get("content", "").strip()):
                # 跳过空块
                i += 1
                continue
            
            # 规则2：如果DescriptiveText块紧接Table块，且DescriptiveText块是短文本，
            # 提取为Table的title并合并
            if (i + 1 < len(blocks) and
                current_block["blockType"] == "DescriptiveText" and
                blocks[i + 1]["blockType"] == "Table"):
                # 检查DescriptiveText块是否是短文本（结构特征：单行或几行，且不包含太多内容）
                content = current_block.get("content", "")
                content_lines = content.strip().split("\n")
                non_empty_lines = [line.strip() for line in content_lines if line.strip()]
                
                # 结构规则：如果只有1-3行非空文本，且每行长度不超过100字符，认为是标题
                if (len(non_empty_lines) <= 3 and 
                    all(len(line) <= 100 for line in non_empty_lines)):
                    # 提取标题（取最后一行非空文本，通常是表格标题）
                    title = non_empty_lines[-1] if non_empty_lines else None
                    if title:
                        # 将标题合并到Table块
                        next_block = blocks[i + 1].copy()
                        next_block["title"] = title
                        next_block["start_line"] = current_block["start_line"]  # 更新起始行
                        optimized_blocks.append(next_block)
                        i += 2  # 跳过DescriptiveText和Table块
                        continue
            
            # 其他情况，直接添加当前块
            optimized_blocks.append(current_block)
            i += 1
        
        # 重新分配block_id（保持连续）
        for idx, block in enumerate(optimized_blocks, 1):
            block["id"] = idx
        
        return optimized_blocks
    
    def _apply_simple_optimizations(self, blocks: list) -> list:
        """
        应用简单的通用优化（不依赖LLM，适用于所有文件类型）
        
        只包含最通用的规则：
        - 过滤空块（已在前面完成）
        - 重新分配block_id
        
        Args:
            blocks: 块列表
            
        Returns:
            优化后的块列表
        """
        # 重新分配block_id
        for idx, block in enumerate(blocks, 1):
            block["id"] = idx
        
        return blocks
    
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
    
    def _generate_split_block_function(self, blocks_result: Dict[str, Any], file_path: str) -> str:
        """
        生成split_block函数代码，用于运行时动态识别块
        
        Args:
            blocks_result: 块拆分结果（用于参考）
            file_path: 文件路径（用于分析）
            
        Returns:
            split_block函数的Python代码字符串
        """
        logger.info("🔧 [分析 Agent] 开始生成split_block函数...")
        
        try:
            # 读取文件分析特征
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                sample_lines = f.readlines()[:100]  # 采样前100行分析特征
            
            # 分析section分隔符模式
            section_separator_pattern = r'^\+[-=]{10,}(\+[-=]{10,})*\+?\s*$'
            has_section_separators = any(
                re.match(section_separator_pattern, line.strip()) and '|' not in line.strip()
                for line in sample_lines
            )
            
            # 生成split_block函数代码
            split_block_code = f'''def split_block(file_path: str) -> List[Dict[str, Any]]:
    """
    识别文件中的块并生成块配置
    
    该函数基于文件格式规则动态识别块，适用于同一类文件格式的所有文件。
    
    Args:
        file_path: 输入文件路径
        
    Returns:
        blocks_config列表，格式：
        [
            {{
                "id": int,
                "start_line": int,
                "end_line": int,
                "block_type": str,  # "KeyValues" | "Table" | "DescriptiveText"
                "handler_func": str  # "process_keyvalues_block" | "process_table_block" | "process_descriptivetext_block"
            }},
            ...
        ]
    """
    import re
    from typing import List, Dict, Any
    
    # 读取文件所有行
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        all_lines = f.readlines()
    
    # 识别section边界
    section_map = {{}}
    current_section_id = 1
    current_section = {{
        "section_title": None,
        "section_separator_line": None,
        "section_id": current_section_id,
    }}
    
    # Section分隔符模式：+---+格式，但不包含|字符
    section_separator_pattern = re.compile(r'^\\+[-=]{{10,}}(\\+[-=]{{10,}})*\\+?\\s*$')
    
    for i, line in enumerate(all_lines, 1):  # 1-based
        stripped = line.strip()
        
        # 如果包含|字符，这是表格的一部分，不是section分隔符
        if '|' in stripped:
            section_map[i] = current_section
        elif section_separator_pattern.match(stripped):
            # 创建新section
            current_section_id += 1
            current_section = {{
                "section_title": None,
                "section_separator_line": i,
                "section_id": current_section_id,
            }}
            section_map[i] = current_section
        elif len(stripped) > 10:
            # 检查其他类型的分隔符
            separator_chars = sum(1 for c in stripped if c in "-=+")
            if separator_chars >= len(stripped) * 0.5 and '|' not in stripped:
                # 提取section标题
                title_match = re.search(r"[-=+]{{3,}}\\s*([^-=+]+?)\\s*[-=+]{{3,}}", stripped)
                if title_match:
                    section_title = title_match.group(1).strip()
                    current_section_id += 1
                    current_section = {{
                        "section_title": section_title,
                        "section_separator_line": i,
                        "section_id": current_section_id,
                    }}
                    section_map[i] = current_section
                else:
                    current_section_id += 1
                    current_section = {{
                        "section_title": None,
                        "section_separator_line": i,
                        "section_id": current_section_id,
                    }}
                    section_map[i] = current_section
            else:
                section_map[i] = current_section
        else:
            section_map[i] = current_section
    
    def detect_line_format(line: str) -> str:
        """检测单行的格式类型"""
        stripped = line.strip()
        
        if not stripped:
            return "description"
        
        # 优先检测：如果包含|字符，可能是表格的一部分
        if '|' in stripped:
            if ('+' in stripped or '-' in stripped or '=' in stripped) and stripped.count('|') >= 2:
                return "tabular"
            elif stripped.count('|') >= 2:
                return "tabular"
        
        # 检测表格分隔线（=分隔线，包含|字符）
        if stripped.startswith(("+", "-", "=")) and '|' in stripped:
            if stripped.count('=') >= len(stripped) * 0.3 and stripped.count('|') >= 2:
                return "tabular"
        
        # Section分割线：不包含|字符的纯分隔符
        if stripped.startswith(("+", "-", "=", "#")) and '|' not in stripped:
            return "description"
        
        # 检测键值对
        colon_pos = stripped.find(":")
        equal_pos = stripped.find("=")
        
        # 检测冒号分隔的键值对
        if colon_pos > 0:
            before_colon = stripped[:colon_pos].strip()
            after_colon = stripped[colon_pos+1:].strip()
            
            if len(before_colon) > 0 and len(after_colon) > 0:
                if re.search(r"[A-Za-z0-9]", before_colon):
                    return "key_value"
        
        # 检测等号分隔的键值对
        if equal_pos > 0:
            before_equal = stripped[:equal_pos].strip()
            after_equal = stripped[equal_pos+1:].strip()
            
            if len(before_equal) > 0 and len(after_equal) > 0:
                if re.search(r"[A-Za-z0-9]", before_equal):
                    return "key_value"
        
        # 检测表格（兜底）
        table_row_pattern = re.compile(r'^\\s*\\|.*\\|.*\\|')
        if table_row_pattern.match(stripped):
            return "tabular"
        
        # 检测其他表格分隔符
        separators = ["\\t", ",", ";"]
        for sep in separators:
            parts = stripped.split(sep)
            if len(parts) >= 3:
                if all(len(p.strip()) > 0 for p in parts[:3]):
                    return "tabular"
        
        # 默认描述性文本
        return "description"
    
    def format_to_block_type(format_type: str) -> str:
        """将格式类型转换为blockType"""
        mapping = {{
            "key_value": "KeyValues",
            "tabular": "Table",
            "description": "DescriptiveText",
        }}
        return mapping.get(format_type, "DescriptiveText")
    
    # 按格式拆分块
    blocks_config = []
    current_block = None
    block_id = 0
    
    for i, line in enumerate(all_lines, 1):  # 1-based
        stripped = line.strip()
        
        # 检测当前行的格式类型
        line_format = detect_line_format(line)
        
        # 检查是否是分隔符行
        is_separator = False
        is_table_separator = False
        
        # 优先检查：如果当前块是Table类型，且当前行是表格分隔线，继续添加到当前块
        if (current_block and 
            current_block["block_type"] == "Table" and
            len(stripped) > 10):
            separator_chars = sum(1 for c in stripped if c in "-=+")
            if separator_chars >= len(stripped) * 0.5:
                if (stripped.count('=') >= len(stripped) * 0.3 and '|' in stripped):
                    if i < len(all_lines):
                        next_line = all_lines[i].strip()
                        if '|' in next_line and next_line.count('|') >= 2:
                            is_table_separator = True
                    if not is_table_separator and stripped.count('=') >= len(stripped) * 0.3 and '|' in stripped:
                        is_table_separator = True
                    
                    if is_table_separator:
                        current_block["end_line"] = i
                        continue
        
        # 检查是否是其他分隔符行
        if len(stripped) > 10:
            separator_chars = sum(1 for c in stripped if c in "-=+")
            if separator_chars >= len(stripped) * 0.5:
                if '|' in stripped:
                    if current_block and current_block["block_type"] == "Table":
                        current_block["end_line"] = i
                        continue
                    is_separator = False
                else:
                    is_separator = True
                
                if is_separator and not is_table_separator:
                    if current_block:
                        current_block["end_line"] = i - 1
                        blocks_config.append(current_block)
                        current_block = None
                    continue
        
        # 获取当前行的section信息
        section_info = section_map.get(i)
        if section_info is None:
            section_info = {{
                "section_title": None,
                "section_separator_line": None,
                "section_id": 1,
            }}
        
        # 特殊处理：如果当前块是Table类型，且当前行也是表格行，继续添加到当前块
        if (current_block and 
            current_block["block_type"] == "Table" and
            (line_format == "tabular" or is_table_separator)):
            current_block["end_line"] = i
            continue
        
        # 如果格式变化或section变化，创建新块
        is_title_line = False
        if line_format == "description" and stripped.endswith(":"):
            if i < len(all_lines):
                next_line = all_lines[i].strip()
                next_format = detect_line_format(next_line)
                if next_format == "key_value":
                    is_title_line = True
                    line_format = "key_value"
        
        should_split = False
        if current_block is None:
            should_split = False
        elif current_block["block_type"] != format_to_block_type(line_format):
            if (current_block["block_type"] == "KeyValues" and 
                is_title_line and 
                line_format == "key_value"):
                should_split = False
            else:
                should_split = True
        elif current_block.get("section_id", 1) != section_info.get("section_id", 1):
            if (current_block["block_type"] == "Table" and 
                line_format == "tabular"):
                should_split = False
            else:
                should_split = True
        else:
            should_split = False
        
        if current_block is None:
            block_id += 1
            block_type = format_to_block_type(line_format)
            if block_type == "KeyValues":
                handler_func = "process_keyvalues_block"
            elif block_type == "Table":
                handler_func = "process_table_block"
            else:
                handler_func = "process_descriptivetext_block"
            current_block = {{
                "id": block_id,
                "start_line": i,
                "end_line": i,
                "block_type": block_type,
                "handler_func": handler_func,
                "section_id": section_info.get("section_id", 1),
            }}
        elif should_split:
            current_block["end_line"] = i - 1
            blocks_config.append(current_block)
            
            block_id += 1
            block_type = format_to_block_type(line_format)
            if block_type == "KeyValues":
                handler_func = "process_keyvalues_block"
            elif block_type == "Table":
                handler_func = "process_table_block"
            else:
                handler_func = "process_descriptivetext_block"
            current_block = {{
                "id": block_id,
                "start_line": i,
                "end_line": i,
                "block_type": block_type,
                "handler_func": handler_func,
                "section_id": section_info.get("section_id", 1),
            }}
        else:
            current_block["end_line"] = i
    
    # 保存最后一个块
    if current_block:
        blocks_config.append(current_block)
    
    return blocks_config
'''
            
            # 验证生成的代码不为空
            if not split_block_code or not split_block_code.strip():
                raise ValueError("生成的split_block函数代码为空")
            
            logger.info(f"✓ [分析 Agent] split_block函数生成完成，代码长度: {len(split_block_code)} 字符")
            return split_block_code
        except Exception as e:
            logger.error(f"❌ [分析 Agent] 生成split_block函数失败: {e}", exc_info=True)
            # 不返回后备方案，直接抛出异常，让调用者知道问题
            raise RuntimeError(f"split_block函数生成失败，无法继续: {e}") from e
    
    def _generate_basic_split_block_function(self) -> str:
        """
        生成基本的split_block函数（后备方案）
        
        Returns:
            基本的split_block函数代码
        """
        return '''def split_block(file_path: str) -> List[Dict[str, Any]]:
    """
    识别文件中的块并生成块配置（基本版本）
    
    Args:
        file_path: 输入文件路径
        
    Returns:
        blocks_config列表
    """
    import re
    from typing import List, Dict, Any
    
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        all_lines = f.readlines()
    
    blocks_config = []
    current_block = None
    block_id = 0
    
    def detect_line_format(line: str) -> str:
        """检测单行的格式类型"""
        stripped = line.strip()
        if not stripped:
            return "description"
        if '|' in stripped and stripped.count('|') >= 2:
            return "tabular"
        colon_pos = stripped.find(":")
        if colon_pos > 0:
            before_colon = stripped[:colon_pos].strip()
            after_colon = stripped[colon_pos+1:].strip()
            if len(before_colon) > 0 and len(after_colon) > 0 and re.search(r"[A-Za-z0-9]", before_colon):
                return "key_value"
        return "description"
    
    def format_to_block_type(format_type: str) -> str:
        """将格式类型转换为blockType"""
        mapping = {
            "key_value": "KeyValues",
            "tabular": "Table",
            "description": "DescriptiveText",
        }
        return mapping.get(format_type, "DescriptiveText")
    
    for i, line in enumerate(all_lines, 1):  # 1-based
        line_format = detect_line_format(line)
        block_type = format_to_block_type(line_format)
        
        if current_block is None:
            block_id += 1
            if block_type == "KeyValues":
                handler_func = "process_keyvalues_block"
            elif block_type == "Table":
                handler_func = "process_table_block"
            else:
                handler_func = "process_descriptivetext_block"
            current_block = {
                "id": block_id,
                "start_line": i,
                "end_line": i,
                "block_type": block_type,
                "handler_func": handler_func,
                "section_id": 1,
            }
        elif current_block["block_type"] != block_type:
            current_block["end_line"] = i - 1
            blocks_config.append(current_block)
            block_id += 1
            if block_type == "KeyValues":
                handler_func = "process_keyvalues_block"
            elif block_type == "Table":
                handler_func = "process_table_block"
            else:
                handler_func = "process_descriptivetext_block"
            current_block = {
                "id": block_id,
                "start_line": i,
                "end_line": i,
                "block_type": block_type,
                "handler_func": handler_func,
                "section_id": 1,
            }
        else:
            current_block["end_line"] = i
    
    if current_block:
        blocks_config.append(current_block)
    
    return blocks_config
'''

