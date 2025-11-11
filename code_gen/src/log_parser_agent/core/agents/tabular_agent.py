"""
表格格式专用 Agent：专门处理表格结构的日志文件
"""
import time
from typing import Dict, Any
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseChatModel

from ..tools import generate_code_template
from ..memory import ConversationMemory


class TabularAgent:
    """表格格式专用 Agent"""

    def __init__(self, llm: BaseChatModel, memory: ConversationMemory = None):
        """
        初始化表格格式专用 Agent

        Args:
            llm: 语言模型实例
            memory: 记忆系统实例
        """
        self.llm = llm
        self.memory = memory

    def generate(self, analysis_result: Dict[str, Any]) -> str:
        """
        生成专门处理表格格式的 Python 代码

        Args:
            analysis_result: 分析结果（来自 AnalyzerAgent）

        Returns:
            Python 代码字符串
        """
        print("📊 [表格 Agent] 开始生成表格格式专用代码...")

        # 使用工具生成基础模板
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        base_code = generate_code_template(file_analysis, pattern_info)

        # 使用专门的表格优化逻辑
        optimized_code = self._llm_optimize_tabular_code(base_code, analysis_result)

        print("✓ [表格 Agent] 表格专用代码生成完成")
        return optimized_code

    def _llm_optimize_tabular_code(self, base_code: str, analysis_result: Dict[str, Any]) -> str:
        """使用 LLM 优化表格格式代码"""
        system_prompt = """你是一个专业的 Python 开发专家，专门处理表格格式的日志文件转换。

你的任务是优化和增强表格格式日志文件转换为 JSON 的转换代码。

表格格式特点：
1. 数据通常以表格形式呈现，使用 +、-、| 等符号构成表格边框
2. 通常有表头行和数据行
3. 列之间用 | 分隔，行之间用 +---+ 分隔
4. 可能包含数值数据、时间戳等结构化信息

优化重点：
1. 正确解析表格结构，识别表头和数据行
2. 处理列对齐和数据类型转换
3. 保持表格的行列结构完整性
4. 处理多表格情况
5. 优化内存使用，避免一次性加载大文件

请基于以下分析结果优化代码："""

        # 提取表格相关信息
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        # 构建表格分析摘要
        tabular_summary = {
            "has_headers": self._detect_headers(pattern_info),
            "column_count": self._estimate_columns(pattern_info),
            "data_types": self._infer_data_types(pattern_info),
            "sample_structure": self._extract_table_structure(pattern_info)
        }

        user_prompt = f"""请优化以下表格格式转换代码：

文件分析信息：
- 文件总行数: {file_analysis.get('total_lines', 0)}
- 检测到的分隔符: {file_analysis.get('delimiters', [])}
- 表格摘要: {tabular_summary}

原始代码模板：
{base_code}

请生成优化后的完整Python代码，专门处理表格格式文件。"""

        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]

            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time
            print(f"⏱️  [表格 Agent] LLM代码优化耗时: {elapsed_time:.2f}秒")

            # 尝试计算token数量
            try:
                from ..utils.token_counter import count_tokens
                prompt_tokens = count_tokens(system_prompt + user_prompt)
                response_tokens = count_tokens(response.content)
                print(f"📊 [表格 Agent] Token统计 - 输入: {prompt_tokens:,}, 输出: {response_tokens:,}")
            except Exception:
                pass

            return response.content

        except Exception as e:
            print(f"⚠️ [表格 Agent] LLM优化失败: {e}，返回原始代码")
            return base_code

    def _detect_headers(self, pattern_info: Dict[str, Any]) -> bool:
        """检测是否存在表头"""
        sections = pattern_info.get("sections", [])
        for section in sections:
            # section 是一个字典，包含 title, separator, content 等字段
            title = section.get("title", "")
            if title and ("header" in title.lower() or "表头" in title.lower()):
                return True
        return False

    def _estimate_columns(self, pattern_info: Dict[str, Any]) -> int:
        """估算列数"""
        tabular_info = pattern_info.get("tabular_info", {})
        if tabular_info and "columns" in tabular_info:
            return len(tabular_info["columns"])

        # 从示例行估算
        sample_lines = pattern_info.get("sample_lines", [])
        max_pipes = 0
        for line in sample_lines[:10]:
            pipe_count = line.count('|')
            max_pipes = max(max_pipes, pipe_count)

        return max_pipes - 1 if max_pipes > 1 else 4  # 默认4列

    def _infer_data_types(self, pattern_info: Dict[str, Any]) -> Dict[str, str]:
        """推断数据类型"""
        return {
            "timestamp": "detected",  # 通常表格都有时间戳
            "numeric": "detected",    # 大部分表格包含数值
            "text": "detected"        # 也包含文本
        }

    def _extract_table_structure(self, pattern_info: Dict[str, Any]) -> str:
        """提取表格结构示例"""
        sample_lines = pattern_info.get("sample_lines", [])[:5]
        return "\n".join(sample_lines)
