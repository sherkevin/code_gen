"""
键值对格式专用 Agent：专门处理键值对结构的日志文件
"""
import time
from typing import Dict, Any
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseChatModel

from ..tools import generate_code_template
from ..memory import ConversationMemory


class KVAgent:
    """键值对格式专用 Agent"""

    def __init__(self, llm: BaseChatModel, memory: ConversationMemory = None):
        """
        初始化键值对格式专用 Agent

        Args:
            llm: 语言模型实例
            memory: 记忆系统实例
        """
        self.llm = llm
        self.memory = memory

    def generate(self, analysis_result: Dict[str, Any]) -> str:
        """
        生成专门处理键值对格式的 Python 代码

        Args:
            analysis_result: 分析结果（来自 AnalyzerAgent）

        Returns:
            Python 代码字符串
        """
        print("🔑 [KV Agent] 开始生成键值对格式专用代码...")

        # 使用工具生成基础模板
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        base_code = generate_code_template(file_analysis, pattern_info)

        # 使用专门的键值对优化逻辑
        optimized_code = self._llm_optimize_kv_code(base_code, analysis_result)

        print("✓ [KV Agent] 键值对专用代码生成完成")
        return optimized_code

    def _llm_optimize_kv_code(self, base_code: str, analysis_result: Dict[str, Any]) -> str:
        """使用 LLM 优化键值对格式代码"""
        system_prompt = """你是一个专业的 Python 开发专家，专门处理键值对格式的日志文件转换。

你的任务是优化和增强键值对格式日志文件转换为 JSON 的转换代码。

键值对格式特点：
1. 数据以"key: value"或"key = value"格式呈现
2. 通常有层次结构，不同缩进表示不同层级
3. 可能包含嵌套对象或数组
4. 值类型多样：字符串、数字、布尔值、列表等

优化重点：
1. 正确解析键值对，支持多种分隔符（:、=、->等）
2. 处理缩进和层次结构
3. 智能识别数据类型（字符串、数字、布尔值等）
4. 处理多行值和复杂值格式
5. 保持键值对的完整性和结构

请基于以下分析结果优化代码："""

        # 提取键值对相关信息
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        # 构建键值对分析摘要
        kv_summary = {
            "key_value_pairs": pattern_info.get("key_value_pairs", [])[:10],  # 只显示前10个
            "has_hierarchy": self._detect_hierarchy(pattern_info),
            "separators": self._detect_separators(pattern_info),
            "value_types": self._infer_value_types(pattern_info),
            "sample_structure": self._extract_kv_structure(pattern_info)
        }

        user_prompt = f"""请优化以下键值对格式转换代码：

文件分析信息：
- 文件总行数: {file_analysis.get('total_lines', 0)}
- 检测到的分隔符: {file_analysis.get('delimiters', [])}
- 键值对摘要: {kv_summary}

原始代码模板：
{base_code}

请生成优化后的完整Python代码，专门处理键值对格式文件。"""

        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]

            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time
            print(f"⏱️  [KV Agent] LLM代码优化耗时: {elapsed_time:.2f}秒")

            # 尝试计算token数量
            try:
                from ..utils.token_counter import count_tokens
                prompt_tokens = count_tokens(system_prompt + user_prompt)
                response_tokens = count_tokens(response.content)
                print(f"📊 [KV Agent] Token统计 - 输入: {prompt_tokens:,}, 输出: {response_tokens:,}")
            except Exception:
                pass

            return response.content

        except Exception as e:
            print(f"⚠️ [KV Agent] LLM优化失败: {e}，返回原始代码")
            return base_code

    def _detect_hierarchy(self, pattern_info: Dict[str, Any]) -> bool:
        """检测是否存在层次结构"""
        sample_lines = pattern_info.get("sample_lines", [])
        indented_lines = [line for line in sample_lines if line.startswith(' ') or line.startswith('\t')]
        return len(indented_lines) > len(sample_lines) * 0.1  # 10%以上行有缩进

    def _detect_separators(self, pattern_info: Dict[str, Any]) -> list:
        """检测使用的分隔符"""
        separators = []
        sample_lines = pattern_info.get("sample_lines", [])[:20]

        if any(': ' in line for line in sample_lines):
            separators.append(': ')
        if any(' = ' in line for line in sample_lines):
            separators.append(' = ')
        if any(':' in line and ': ' not in line for line in sample_lines):
            separators.append(':')

        return separators

    def _infer_value_types(self, pattern_info: Dict[str, Any]) -> Dict[str, bool]:
        """推断值类型"""
        kv_pairs = pattern_info.get("key_value_pairs", [])
        types = {"string": False, "number": False, "boolean": False, "list": False}

        for pair in kv_pairs:
            value = pair.get("value", "").strip()
            if value.replace('.', '').replace('-', '').isdigit():
                types["number"] = True
            elif value.lower() in ['true', 'false', 'yes', 'no']:
                types["boolean"] = True
            elif value.startswith('[') and value.endswith(']'):
                types["list"] = True
            elif len(value) > 0:
                types["string"] = True

        return types

    def _extract_kv_structure(self, pattern_info: Dict[str, Any]) -> str:
        """提取键值对结构示例"""
        kv_pairs = pattern_info.get("key_value_pairs", [])[:5]
        sample_lines = pattern_info.get("sample_lines", [])[:5]
        return "\n".join(sample_lines)
