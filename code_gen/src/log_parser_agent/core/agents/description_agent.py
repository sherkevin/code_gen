"""
描述性格式专用 Agent：专门处理描述性文本的日志文件
"""
import time
from typing import Dict, Any
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseChatModel

from ..tools import generate_code_template
from ..memory import ConversationMemory


class DescriptionAgent:
    """描述性格式专用 Agent"""

    def __init__(self, llm: BaseChatModel, memory: ConversationMemory = None):
        """
        初始化描述性格式专用 Agent

        Args:
            llm: 语言模型实例
            memory: 记忆系统实例
        """
        self.llm = llm
        self.memory = memory

    def generate(self, analysis_result: Dict[str, Any]) -> str:
        """
        生成专门处理描述性格式的 Python 代码

        Args:
            analysis_result: 分析结果（来自 AnalyzerAgent）

        Returns:
            Python 代码字符串
        """
        print("📝 [描述 Agent] 开始生成描述性格式专用代码...")

        # 使用工具生成基础模板
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        base_code = generate_code_template(file_analysis, pattern_info)

        # 使用专门的描述性优化逻辑
        optimized_code = self._llm_optimize_description_code(base_code, analysis_result)

        print("✓ [描述 Agent] 描述性专用代码生成完成")
        return optimized_code

    def _llm_optimize_description_code(self, base_code: str, analysis_result: Dict[str, Any]) -> str:
        """使用 LLM 优化描述性格式代码"""
        system_prompt = """你是一个专业的 Python 开发专家，专门处理描述性文本格式的日志文件转换。

你的任务是优化和增强描述性文本格式日志文件转换为 JSON 的转换代码。

描述性文本格式特点：
1. 主要包含自然语言描述、句子和段落
2. 可能包含少量结构化信息（如标题、列表等）
3. 信息密度较低，需要提取关键实体和关系
4. 可能包含时间信息、状态描述、错误信息等

优化重点：
1. 识别和提取关键信息实体（时间、状态、数值等）
2. 处理多行文本和段落结构
3. 保持原文的完整性和可读性
4. 智能分段和分类存储
5. 处理特殊格式（如列表、编号等）

请基于以下分析结果优化代码："""

        # 提取描述性相关信息
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        # 构建描述性分析摘要
        description_summary = {
            "has_sentences": self._detect_sentences(pattern_info),
            "has_lists": self._detect_lists(pattern_info),
            "has_timestamps": self._detect_timestamps(pattern_info),
            "text_density": self._calculate_text_density(pattern_info),
            "sample_structure": self._extract_description_structure(pattern_info)
        }

        user_prompt = f"""请优化以下描述性格式转换代码：

文件分析信息：
- 文件总行数: {file_analysis.get('total_lines', 0)}
- 检测到的分隔符: {file_analysis.get('delimiters', [])}
- 描述性摘要: {description_summary}

原始代码模板：
{base_code}

请生成优化后的完整Python代码，专门处理描述性文本格式文件。"""

        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]

            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time
            print(f"⏱️  [描述 Agent] LLM代码优化耗时: {elapsed_time:.2f}秒")

            # 尝试计算token数量
            try:
                from ..utils.token_counter import count_tokens
                prompt_tokens = count_tokens(system_prompt + user_prompt)
                response_tokens = count_tokens(response.content)
                print(f"📊 [描述 Agent] Token统计 - 输入: {prompt_tokens:,}, 输出: {response_tokens:,}")
            except Exception:
                pass

            return response.content

        except Exception as e:
            print(f"⚠️ [描述 Agent] LLM优化失败: {e}，返回原始代码")
            return base_code

    def _detect_sentences(self, pattern_info: Dict[str, Any]) -> bool:
        """检测是否包含句子结构"""
        sample_lines = pattern_info.get("sample_lines", [])
        sentence_indicators = ['。', '，', '；', '！', '？', '.', ',', ';', '!', '?']

        sentence_lines = 0
        for line in sample_lines[:20]:
            if len(line.strip()) > 10 and any(indicator in line for indicator in sentence_indicators):
                sentence_lines += 1

        return sentence_lines > len(sample_lines[:20]) * 0.3  # 30%以上是句子

    def _detect_lists(self, pattern_info: Dict[str, Any]) -> bool:
        """检测是否包含列表结构"""
        sample_lines = pattern_info.get("sample_lines", [])
        list_indicators = ['-', '*', '•', '1.', '2.', '3.']

        list_lines = 0
        for line in sample_lines[:20]:
            if any(line.strip().startswith(indicator) for indicator in list_indicators):
                list_lines += 1

        return list_lines > 2  # 至少3行列表项

    def _detect_timestamps(self, pattern_info: Dict[str, Any]) -> bool:
        """检测是否包含时间戳"""
        sample_lines = pattern_info.get("sample_lines", [])
        import re

        timestamp_patterns = [
            r'\d{2}:\d{2}:\d{2}',  # HH:MM:SS
            r'\d{4}-\d{2}-\d{2}',  # YYYY-MM-DD
            r'\d{2}/\d{2}/\d{4}',  # MM/DD/YYYY
        ]

        for line in sample_lines[:20]:
            for pattern in timestamp_patterns:
                if re.search(pattern, line):
                    return True

        return False

    def _calculate_text_density(self, pattern_info: Dict[str, Any]) -> float:
        """计算文本密度"""
        sample_lines = pattern_info.get("sample_lines", [])[:20]
        if not sample_lines:
            return 0.0

        total_chars = sum(len(line) for line in sample_lines)
        avg_chars_per_line = total_chars / len(sample_lines)

        # 文本密度：每行平均字符数（归一化到0-1）
        return min(avg_chars_per_line / 100, 1.0)

    def _extract_description_structure(self, pattern_info: Dict[str, Any]) -> str:
        """提取描述性结构示例"""
        sample_lines = pattern_info.get("sample_lines", [])[:5]
        return "\n".join(sample_lines)
