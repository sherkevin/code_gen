"""
表格格式专用 Agent：专门处理表格结构的日志文件
"""
import time
from typing import Dict, Any, Optional, List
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
        previous_code: Optional[str] = None,
        blocks: Optional[List[Dict[str, Any]]] = None,
        block_type: Optional[str] = None
    ) -> str:
        """
        生成专门处理表格格式的 Python 代码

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
            logger.info("📊 [表格 Agent] 开始修正代码...")
        elif is_block_mode:
            logger.info(f"📊 [表格 Agent] 开始为 {len(blocks)} 个 Table 块生成脚本...")
        else:
            logger.info("📊 [表格 Agent] 开始生成表格格式专用代码...")

        # 如果使用块模式，生成基于块的脚本
        if is_block_mode:
            return self._generate_block_based_code(blocks, block_type or "Table")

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
    处理 Table 块 {block_id}
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {{
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }}
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\\s*\\|.*\\|.*\\|')
    table_separator_pattern = re.compile(r'^[\\+\\-\\|=\\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{{i+1}}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{{i+1}}")
                result["headers"] = merged_headers if merged_headers else [f"Col{{i+1}}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{{i+1}}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{{i+1}}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {{}}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{{i+1}}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
    return result
'''
            block_functions.append(func_code)
        
        # 生成完整脚本
        code = f'''"""
Table 块处理脚本
自动生成：处理 {len(blocks)} 个 Table 块
"""
from typing import Dict, Any, List

{chr(10).join(block_functions)}
'''
        return code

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
