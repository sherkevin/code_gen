"""
描述性格式专用 Agent：专门处理描述性文本的日志文件
"""
import time
from typing import Dict, Any, Optional, List
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseChatModel

from ..tools import generate_code_template
from ..tools.code_extractor import clean_code_response
from ..memory import ConversationMemory
from ..utils.logger import get_logger
from ..templates.agents.description.prompts import (
    DESCRIPTION_AGENT_SYSTEM_PROMPT,
    DESCRIPTION_AGENT_USER_PROMPT_TEMPLATE,
    DESCRIPTION_AGENT_CORRECTION_PROMPT_TEMPLATE
)
from ..templates.agents.critic.prompts import (
    CRITIC_AGENT_SYSTEM_PROMPT,
    CRITIC_OPTIMIZATION_PROMPT_TEMPLATE
)

logger = get_logger(__name__)


class DescriptionAgent:
    """描述性格式专用 Agent"""

    def __init__(self, llm: BaseChatModel, memory: Optional[ConversationMemory] = None):
        """
        初始化描述性格式专用 Agent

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
        previous_code: Optional[str] = None,
        blocks: Optional[List[Dict[str, Any]]] = None,
        block_type: Optional[str] = None
    ) -> str:
        """
        生成专门处理描述性格式的 Python 代码

        Args:
            analysis_result: 分析结果（来自 AnalyzerAgent）
            validation_errors: 验证错误列表（用于修正模式）
            previous_code: 上一次生成的代码（用于修正模式）
            blocks: 块列表（新架构：基于块生成）
            block_type: 块类型（新架构）

        Returns:
            Python 代码字符串
        """
        # 判断是否为修正模式
        is_correction_mode = validation_errors and previous_code
        
        # 判断是否为块模式（新架构）
        is_block_mode = blocks is not None and len(blocks) > 0
        
        if is_correction_mode:
            logger.info("📝 [描述 Agent] 开始修正代码...")
        elif is_block_mode:
            logger.info(f"📝 [描述 Agent] 开始为 {len(blocks)} 个 DescriptiveText 块生成脚本...")
        else:
            logger.info("📝 [描述 Agent] 开始生成描述性格式专用代码...")

        # 如果使用块模式，生成基于块的脚本
        if is_block_mode:
            return self._generate_block_based_code(blocks, block_type or "DescriptiveText")

        # 使用工具生成基础模板
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        base_code = generate_code_template(file_analysis, pattern_info)

        # 使用专门的描述性优化逻辑
        if is_correction_mode:
            # 类型断言：is_correction_mode 确保这两个参数不为 None
            assert validation_errors is not None and previous_code is not None
            optimized_code = self._llm_correct_description_code(
                base_code, 
                analysis_result,
                validation_errors,
                previous_code
            )
        else:
            optimized_code = self._llm_optimize_description_code(base_code, analysis_result)

        logger.info("✓ [描述 Agent] 描述性专用代码生成完成")
        return optimized_code
    
    def _generate_block_based_code(self, blocks: List[Dict[str, Any]], block_type: str) -> str:
        """
        基于块生成代码（新架构）
        
        Args:
            blocks: 块列表
            block_type: 块类型
            
        Returns:
            Python 代码字符串
        """
        # 生成处理这些块的函数
        block_functions = []
        for block in blocks:
            block_id = block.get("id")
            start_line = block.get("start_line")
            end_line = block.get("end_line")
            
            func_name = f"process_{block_type.lower()}_block_{block_id}"
            func_code = f'''def {func_name}(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 {block_id}
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {{
        "blockType": "DescriptiveText",
        "text": "",
    }}
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result
'''
            block_functions.append(func_code)
        
        # 生成完整脚本
        code = f'''"""
DescriptiveText 块处理脚本
自动生成：处理 {len(blocks)} 个 DescriptiveText 块
"""
from typing import Dict, Any, List

{chr(10).join(block_functions)}
'''
        return code

    def _llm_optimize_description_code(self, base_code: str, analysis_result: Dict[str, Any]) -> str:
        """使用 LLM 优化描述性格式代码"""
        system_prompt = DESCRIPTION_AGENT_SYSTEM_PROMPT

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

        user_prompt = DESCRIPTION_AGENT_USER_PROMPT_TEMPLATE.format(
            total_lines=file_analysis.get('total_lines', 0),
            delimiters=file_analysis.get('delimiters', []),
            description_summary=description_summary,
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
            logger.debug(f"⏱️  [描述 Agent] LLM代码优化耗时: {elapsed_time:.2f}秒")

            # 尝试计算token数量
            try:
                from ..utils.token_counter import count_tokens
                prompt_tokens = count_tokens(system_prompt + user_prompt)
                response_tokens = count_tokens(response.content)
                logger.debug(f"📊 [描述 Agent] Token统计 - 输入: {prompt_tokens:,}, 输出: {response_tokens:,}")
            except Exception:
                pass

            # 提取纯代码
            cleaned_code = clean_code_response(response.content)
            return cleaned_code

        except Exception as e:
            logger.warning(f"⚠️ [描述 Agent] LLM优化失败: {e}，返回原始代码", exc_info=True)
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
    
    def _llm_correct_description_code(
        self, 
        base_code: str, 
        analysis_result: Dict[str, Any],
        validation_errors: list,
        previous_code: str
    ) -> str:
        """使用 LLM 修正描述性格式代码"""
        system_prompt = DESCRIPTION_AGENT_SYSTEM_PROMPT
        
        # 格式化错误信息
        errors_text = "\n".join([f"- {error}" for error in validation_errors[:10]])
        
        user_prompt = DESCRIPTION_AGENT_CORRECTION_PROMPT_TEMPLATE.format(
            previous_code=previous_code[:2000],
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
            logger.debug(f"⏱️  [描述 Agent] LLM代码修正耗时: {elapsed_time:.2f}秒")
            
            # 提取纯代码
            cleaned_code = clean_code_response(response.content)
            return cleaned_code
            
        except Exception as e:
            logger.warning(f"⚠️ [描述 Agent] LLM修正失败: {e}，返回原始代码", exc_info=True)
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
        logger.info("📝 [描述 Agent] 开始分块优化描述性代码...")
        
        system_prompt = CRITIC_AGENT_SYSTEM_PROMPT
        
        user_prompt = CRITIC_OPTIMIZATION_PROMPT_TEMPLATE.format(
            section_type="描述性文本处理部分 (DESCRIPTION)",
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
            logger.debug(f"⏱️  [描述 Agent] 分块优化耗时: {elapsed_time:.2f}秒")
            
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
            logger.warning(f"⚠️ [描述 Agent] 分块优化失败: {e}，返回原始代码块", exc_info=True)
            return section_code
