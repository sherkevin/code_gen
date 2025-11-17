"""
路由 Agent：根据文件格式选择专门的处理 Agent
"""
import re
from typing import Dict, Any, Literal, Optional
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import ToolMessage

from ..tools import analyze_file_structure, detect_pattern_type, classify_file_format, create_router_tools
from ..utils.logger import get_logger
from ..templates.agents.router.prompts import (
    ROUTER_AGENT_SYSTEM_PROMPT,
    ROUTER_AGENT_USER_PROMPT_TEMPLATE
)
import json

logger = get_logger(__name__)


class RouterAgent:
    """路由 Agent - 使用LangChain Tool机制"""

    def __init__(self, llm: BaseChatModel, enable_llm_tools: bool = True):
        """
        初始化路由 Agent

        Args:
            llm: 语言模型实例
            enable_llm_tools: 是否启用LLM工具调用（默认True）
        """
        self.llm = llm
        self.enable_llm_tools = enable_llm_tools
        
        # 创建工具列表
        self.tools = create_router_tools()
        
        # 创建工具字典（用于工具调用）
        self.tool_map = {tool.name: tool for tool in self.tools}
        
        # 如果启用工具，尝试绑定到LLM
        if self.enable_llm_tools:
            try:
                self.llm_with_tools = llm.bind_tools(self.tools)
                logger.debug("✓ [路由 Agent] LLM工具绑定成功")
            except (NotImplementedError, AttributeError) as e:
                logger.warning(f"⚠️ [路由 Agent] LLM不支持工具绑定: {e}，将禁用工具调用功能")
                self.enable_llm_tools = False
                self.llm_with_tools = llm
        else:
            self.llm_with_tools = llm

    def route(self, file_path: str, analysis_result: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        根据文件格式进行路由选择（基于分析结果）

        Args:
            file_path: 文件路径
            analysis_result: 分析Agent的结果（优先使用）

        Returns:
            路由结果，包含格式类型和推荐的Agent
        """
        logger.info("🔀 [路由 Agent] 开始路由选择...")

        # 优先使用工具检测（确定性方法）
        try:
            format_type, confidence = classify_file_format(file_path)
            logger.info(f"✓ [路由 Agent] 工具检测结果: {format_type} (置信度: {confidence:.2f})")
            
            # 如果工具检测置信度较高（>0.6），直接使用
            if confidence > 0.6:
                agent_type = self._get_agent_for_format(format_type)
                result = {
                    "format_type": format_type,
                    "agent_type": agent_type,
                    "file_analysis": analyze_file_structure(file_path) if not analysis_result else analysis_result.get("file_analysis", {}),
                    "confidence": confidence,
                    "based_on_tool": True
                }
                logger.info(f"✓ [路由 Agent] 路由完成（工具检测）: {format_type} -> {agent_type}")
                return result
        except Exception as e:
            logger.warning(f"⚠️ [路由 Agent] 工具检测失败: {e}，使用备用方法")

        # 备用方法1：使用分析结果（如果可用）
        if analysis_result and "pattern_info" in analysis_result:
            pattern_type = analysis_result["pattern_info"].get("pattern_type", "")
            
            # 将pattern_type映射到format_type
            format_type_mapping = {
                "key_value": "key_value",
                "tabular": "tabular",
                "descriptive": "description",
                "mixed": "unknown"
            }
            
            format_type = format_type_mapping.get(pattern_type, "unknown")
            
            if format_type != "unknown":
                logger.debug(f"✓ [路由 Agent] 基于分析结果路由: {pattern_type} -> {format_type}")
                
                agent_type = self._get_agent_for_format(format_type)
                result = {
                    "format_type": format_type,
                    "agent_type": agent_type,
                    "file_analysis": analysis_result.get("file_analysis", {}),
                    "confidence": 0.7,  # 分析结果置信度中等
                    "based_on_analysis": True
                }
                logger.info(f"✓ [路由 Agent] 路由完成（分析结果）: {format_type} -> {agent_type}")
                return result
        
        # 备用方法2：快速格式检测
        logger.debug("🔀 [路由 Agent] 使用快速格式检测...")
        file_analysis = analyze_file_structure(file_path)
        lines = file_analysis.get("sample_lines", [])
        format_type = self._quick_format_detection(lines)

        # 最后备用：使用LLM进行深入分析（仅在不确定时）
        if format_type == "unknown":
            logger.debug("🔀 [路由 Agent] 快速检测不确定，使用LLM分析...")
            format_type = self._llm_format_analysis(file_analysis, lines)

        # 根据格式类型确定推荐的Agent
        agent_type = self._get_agent_for_format(format_type)

        result = {
            "format_type": format_type,
            "agent_type": agent_type,
            "file_analysis": file_analysis,
            "confidence": self._calculate_confidence(format_type, lines),
            "based_on_analysis": False
        }

        logger.info(f"✓ [路由 Agent] 路由完成: {format_type} -> {agent_type}")
        return result

    def _quick_format_detection(self, lines: list) -> str:
        """
        快速格式检测

        Args:
            lines: 文件行列表

        Returns:
            格式类型: "tabular", "key_value", "description", "unknown"
        """
        if not lines:
            return "unknown"

        # 检查前100行（增加样本量以提高准确性）
        sample_lines = lines[:100]
        non_empty_lines = [line for line in sample_lines if line.strip()]
        
        if not non_empty_lines:
            return "unknown"

        # 改进的表格检测：检查表格行模式（| ... | ... |）
        table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')  # 至少包含两个|分隔符
        table_marker_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+或|===|）
        
        table_row_count = 0
        table_marker_count = 0
        
        for line in non_empty_lines:
            stripped = line.strip()
            # 检测表格行（包含多个|分隔符）
            if table_row_pattern.match(stripped):
                table_row_count += 1
            # 检测表格分隔线
            elif table_marker_pattern.match(stripped):
                table_marker_count += 1
        
        # 如果表格行或分隔线超过15%，优先认为是表格格式
        table_ratio = (table_row_count + table_marker_count) / len(non_empty_lines)
        if table_ratio > 0.15:
            logger.debug(f"✓ [路由 Agent] 检测到表格格式: 表格行={table_row_count}, 分隔线={table_marker_count}, 比例={table_ratio:.2%}")
            return "tabular"

        # 检查键值对特征
        kv_indicators = [': ', ' : ', '=']
        kv_score = 0

        for line in sample_lines:
            if any(indicator in line for indicator in kv_indicators):
                kv_score += 1

        # 如果键值对特征超过30%，认为是键值对格式
        if kv_score / len(sample_lines) > 0.3:
            return "key_value"

        # 检查是否主要是描述性文本（句子）
        sentence_indicators = ['。', '，', '；', '！', '？', '.', ',', ';', '!', '?']
        sentence_score = 0

        for line in sample_lines:
            if len(line.strip()) > 10 and any(indicator in line for indicator in sentence_indicators):
                sentence_score += 1

        if sentence_score / len(sample_lines) > 0.1:
            return "description"

        return "unknown"

    def _llm_format_analysis(self, file_analysis: Dict[str, Any], lines: list) -> str:
        """使用LLM进行深入格式分析"""
        import time

        system_prompt = ROUTER_AGENT_SYSTEM_PROMPT

        # 准备分析数据
        sample_content = "\n".join(lines[:30])  # 只分析前30行

        user_prompt = ROUTER_AGENT_USER_PROMPT_TEMPLATE.format(
            content_preview=sample_content
        )

        try:
            from langchain_core.messages import SystemMessage, HumanMessage

            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]

            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time

            # 确保 response.content 是字符串类型
            content = response.content
            if isinstance(content, str):
                format_type = content.strip().lower()
            else:
                # 如果 content 是列表，提取第一个字符串元素
                format_type = str(content[0]).strip().lower() if content else "unknown"
            logger.debug(f"⏱️  [路由 Agent] LLM格式分析耗时: {elapsed_time:.2f}秒")

            # 验证返回的格式类型
            valid_types = ["tabular", "key_value", "description"]
            if format_type in valid_types:
                return format_type
            else:
                logger.warning(f"⚠️ [路由 Agent] LLM返回无效格式类型: {format_type}，使用默认分析")
                return "unknown"

        except Exception as e:
            logger.warning(f"⚠️ [路由 Agent] LLM格式分析失败: {e}，使用默认分析", exc_info=True)
            return "unknown"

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
            "unknown": "general_agent"  # 降级到通用Agent
        }

        return agent_mapping.get(format_type, "general_agent")

    def _calculate_confidence(self, format_type: str, lines: list) -> float:
        """
        计算识别置信度

        Args:
            format_type: 识别的格式类型
            lines: 文件行列表

        Returns:
            置信度分数 (0.0-1.0)
        """
        if format_type == "unknown":
            return 0.0

        # 简单的置信度计算逻辑
        if format_type == "tabular":
            table_chars = sum(1 for line in lines[:50] for char in ['+', '-', '|'] if char in line)
            return min(table_chars / 100, 1.0)  # 归一化到1.0

        elif format_type == "key_value":
            kv_pairs = sum(1 for line in lines[:50] if ': ' in line or ' = ' in line)
            return min(kv_pairs / 20, 1.0)  # 归一化到1.0

        elif format_type == "description":
            # 描述性文本的置信度较低
            return 0.6

        return 0.5
