"""
路由 Agent：根据文件格式选择专门的处理 Agent
"""
from typing import Dict, Any, Literal
from langchain_core.language_models import BaseChatModel

from ..tools import analyze_file_structure, detect_pattern_type


class RouterAgent:
    """路由 Agent"""

    def __init__(self, llm: BaseChatModel):
        """
        初始化路由 Agent

        Args:
            llm: 语言模型实例
        """
        self.llm = llm

    def route(self, file_path: str) -> Dict[str, Any]:
        """
        根据文件格式进行路由选择

        Args:
            file_path: 文件路径

        Returns:
            路由结果，包含格式类型和推荐的Agent
        """
        print("🔀 [路由 Agent] 开始分析文件格式...")

        # 使用工具进行基础分析
        file_analysis = analyze_file_structure(file_path)
        lines = file_analysis.get("sample_lines", [])

        # 快速格式检测
        format_type = self._quick_format_detection(lines)

        # 如果快速检测不确定，使用LLM进行深入分析
        if format_type == "unknown":
            format_type = self._llm_format_analysis(file_analysis, lines)

        # 根据格式类型确定推荐的Agent
        agent_type = self._get_agent_for_format(format_type)

        result = {
            "format_type": format_type,
            "agent_type": agent_type,
            "file_analysis": file_analysis,
            "confidence": self._calculate_confidence(format_type, lines)
        }

        print(f"✓ [路由 Agent] 格式识别完成: {format_type} -> {agent_type}")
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

        # 检查表格特征
        table_indicators = ['+', '-', '|', '===']
        table_score = 0

        # 检查前50行
        sample_lines = lines[:50]

        for line in sample_lines:
            if any(indicator in line for indicator in table_indicators):
                table_score += 1

        # 如果表格特征超过20%，认为是表格格式
        if table_score / len(sample_lines) > 0.2:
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

        system_prompt = """你是一个文件格式分析专家。你的任务是分析日志文件的格式类型。

请根据文件内容判断属于以下哪种格式：
1. tabular - 主要包含表格数据，使用+、-、|等符号构成表格
2. key_value - 主要包含键值对格式，如"key: value"或"key = value"
3. description - 主要是描述性文本、句子或段落

请只返回格式类型，不要其他解释。"""

        # 准备分析数据
        sample_content = "\n".join(lines[:30])  # 只分析前30行

        user_prompt = f"""请分析以下文件内容的格式类型：

文件内容预览：
{sample_content}

请返回格式类型（tabular/key_value/description）："""

        try:
            from langchain_core.messages import SystemMessage, HumanMessage

            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]

            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time

            format_type = response.content.strip().lower()
            print(f"⏱️  [路由 Agent] LLM格式分析耗时: {elapsed_time:.2f}秒")

            # 验证返回的格式类型
            valid_types = ["tabular", "key_value", "description"]
            if format_type in valid_types:
                return format_type
            else:
                print(f"⚠️ [路由 Agent] LLM返回无效格式类型: {format_type}，使用默认分析")
                return "unknown"

        except Exception as e:
            print(f"⚠️ [路由 Agent] LLM格式分析失败: {e}，使用默认分析")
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
