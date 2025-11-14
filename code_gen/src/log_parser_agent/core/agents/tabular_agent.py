"""
表格格式专用 Agent：专门处理表格结构的日志文件
"""
import time
from typing import Dict, Any, Optional
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseChatModel

from ..tools import generate_code_template
from ..tools.code_extractor import clean_code_response
from ..memory import ConversationMemory
from ..utils.logger import get_logger
from ..templates.agents.tabular.prompts import (
    TABULAR_AGENT_SYSTEM_PROMPT,
    TABULAR_AGENT_USER_PROMPT_TEMPLATE,
    TABULAR_AGENT_CORRECTION_PROMPT_TEMPLATE
)
from ..templates.agents.critic.prompts import (
    CRITIC_AGENT_SYSTEM_PROMPT,
    CRITIC_OPTIMIZATION_PROMPT_TEMPLATE
)

logger = get_logger(__name__)


class TabularAgent:
    """表格格式专用 Agent"""

    def __init__(self, llm: BaseChatModel, memory: Optional[ConversationMemory] = None):
        """
        初始化表格格式专用 Agent

        Args:
            llm: 语言模型实例
            memory: 记忆系统实例
        """
        self.llm = llm
        self.memory = memory

    def generate(
        self, 
        analysis_result: Dict[str, Any],
        validation_errors: Optional[list] = None,
        previous_code: Optional[str] = None
    ) -> str:
        """
        生成专门处理表格格式的 Python 代码

        Args:
            analysis_result: 分析结果（来自 AnalyzerAgent）
            validation_errors: 验证错误列表（用于修正模式）
            previous_code: 上一次生成的代码（用于修正模式）

        Returns:
            Python 代码字符串
        """
        # 判断是否为修正模式
        is_correction_mode = validation_errors and previous_code
        
        if is_correction_mode:
            logger.info("📊 [表格 Agent] 开始修正代码...")
        else:
            logger.info("📊 [表格 Agent] 开始生成表格格式专用代码...")

        # 使用工具生成基础模板
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        base_code = generate_code_template(file_analysis, pattern_info)

        # 使用专门的表格优化逻辑
        if is_correction_mode:
            # 类型断言：is_correction_mode 确保这两个参数不为 None
            assert validation_errors is not None and previous_code is not None
            optimized_code = self._llm_correct_tabular_code(
                base_code, 
                analysis_result,
                validation_errors,
                previous_code
            )
        else:
            optimized_code = self._llm_optimize_tabular_code(base_code, analysis_result)

        logger.info("✓ [表格 Agent] 表格专用代码生成完成")
        return optimized_code

    def _llm_optimize_tabular_code(self, base_code: str, analysis_result: Dict[str, Any]) -> str:
        """使用 LLM 优化表格格式代码"""
        system_prompt = TABULAR_AGENT_SYSTEM_PROMPT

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

        user_prompt = TABULAR_AGENT_USER_PROMPT_TEMPLATE.format(
            total_lines=file_analysis.get('total_lines', 0),
            delimiters=file_analysis.get('delimiters', []),
            tabular_summary=tabular_summary,
            base_code=base_code
        )

        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]

            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time
            logger.debug(f"⏱️  [表格 Agent] LLM代码优化耗时: {elapsed_time:.2f}秒")

            # 尝试计算token数量
            try:
                from ..utils.token_counter import count_tokens
                prompt_tokens = count_tokens(system_prompt + user_prompt)
                response_tokens = count_tokens(response.content)
                logger.debug(f"📊 [表格 Agent] Token统计 - 输入: {prompt_tokens:,}, 输出: {response_tokens:,}")
            except Exception:
                pass

            # 提取纯代码
            cleaned_code = clean_code_response(response.content)
            return cleaned_code

        except Exception as e:
            logger.warning(f"⚠️ [表格 Agent] LLM优化失败: {e}，返回原始代码", exc_info=True)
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
    
    def _llm_correct_tabular_code(
        self, 
        base_code: str, 
        analysis_result: Dict[str, Any],
        validation_errors: list,
        previous_code: str
    ) -> str:
        """使用 LLM 修正表格格式代码"""
        system_prompt = TABULAR_AGENT_SYSTEM_PROMPT
        
        # 格式化错误信息
        errors_text = "\n".join([f"- {error}" for error in validation_errors[:10]])  # 限制错误数量
        
        user_prompt = TABULAR_AGENT_CORRECTION_PROMPT_TEMPLATE.format(
            previous_code=previous_code[:2000],  # 限制代码长度
            validation_errors=errors_text
        )
        
        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
            
            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time
            logger.debug(f"⏱️  [表格 Agent] LLM代码修正耗时: {elapsed_time:.2f}秒")
            
            # 提取纯代码
            cleaned_code = clean_code_response(response.content)
            return cleaned_code
            
        except Exception as e:
            logger.warning(f"⚠️ [表格 Agent] LLM修正失败: {e}，返回原始代码", exc_info=True)
            return base_code
    
    def optimize_section(self, section_code: str, feedback: str, full_code_context: str) -> str:
        """
        根据反馈优化代码块（分块优化模式）
        
        Args:
            section_code: 需要优化的代码块
            feedback: 评判反馈内容
            full_code_context: 完整代码上下文
            
        Returns:
            优化后的代码块
        """
        logger.info("📊 [表格 Agent] 开始分块优化表格代码...")
        
        system_prompt = CRITIC_AGENT_SYSTEM_PROMPT
        
        user_prompt = CRITIC_OPTIMIZATION_PROMPT_TEMPLATE.format(
            section_type="表格处理部分 (TABLE)",
            full_code_context=full_code_context[:3000],  # 限制上下文长度
            section_code=section_code,
            feedback=feedback
        )
        
        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
            
            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time
            logger.debug(f"⏱️  [表格 Agent] 分块优化耗时: {elapsed_time:.2f}秒")
            
            # 清理响应内容，移除可能的代码块标记
            optimized_code = response.content.strip()
            # 移除可能的markdown代码块标记
            if optimized_code.startswith("```python"):
                optimized_code = optimized_code[9:]
            if optimized_code.startswith("```"):
                optimized_code = optimized_code[3:]
            if optimized_code.endswith("```"):
                optimized_code = optimized_code[:-3]
            optimized_code = optimized_code.strip()
            
            return optimized_code
            
        except Exception as e:
            logger.warning(f"⚠️ [表格 Agent] 分块优化失败: {e}，返回原始代码块", exc_info=True)
            return section_code
