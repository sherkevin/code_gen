"""
表格格式专用 Agent：专门处理表格结构的日志文件
"""
import time
from pathlib import Path
from typing import Dict, Any, Optional, List
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseChatModel

from ...tools import generate_code_template
from ...tools.code_extractor import clean_code_response
from ...memory import ConversationMemory
from ...utils.logger import get_logger
from ...templates.agents.tabular.prompts import (
    TABULAR_AGENT_SYSTEM_PROMPT,
    TABULAR_AGENT_USER_PROMPT_TEMPLATE,
    TABULAR_AGENT_CORRECTION_PROMPT_TEMPLATE
)
from ...templates.agents.critic.prompts import (
    CRITIC_AGENT_SYSTEM_PROMPT,
    CRITIC_OPTIMIZATION_PROMPT_TEMPLATE
)
from .critic import TabularCritic

logger = get_logger(__name__)


def _load_input_guide() -> str:
    """加载表格智能体的输入格式指南"""
    try:
        # 从templates/agents/tabular/input.md加载
        current_file = Path(__file__).resolve()
        # 从 agents/tabular_agent/__init__.py 到 templates/agents/tabular/input.md
        # agents/tabular_agent/__init__.py -> agents/ -> core/ -> templates/agents/tabular/input.md
        guide_path = current_file.parent.parent.parent / "templates" / "agents" / "tabular" / "input.md"
        if guide_path.exists():
            return guide_path.read_text(encoding="utf-8")
        else:
            logger.warning(f"未找到输入格式指南: {guide_path}")
            return ""
    except Exception as e:
        logger.warning(f"加载输入格式指南失败: {e}")
        return ""


def _load_output_example() -> str:
    """加载表格智能体的输出格式示例"""
    try:
        # 从templates/agents/tabular/output.json加载
        current_file = Path(__file__).resolve()
        output_path = current_file.parent.parent.parent / "templates" / "agents" / "tabular" / "output.json"
        if output_path.exists():
            return output_path.read_text(encoding="utf-8")
        else:
            logger.warning(f"未找到输出格式示例: {output_path}")
            return ""
    except Exception as e:
        logger.warning(f"加载输出格式示例失败: {e}")
        return ""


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
        # 初始化评判器
        self.critic = TabularCritic()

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
        elif is_block_mode and blocks:
            logger.info(f"📊 [表格 Agent] 开始为 {len(blocks)} 个 Table 块生成脚本...")
        else:
            logger.info("📊 [表格 Agent] 开始生成表格格式专用代码...")

        # 如果使用块模式，生成基于块的脚本
        if is_block_mode and blocks:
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
        基于块生成代码（新架构，带评判器循环）
        
        Args:
            blocks: 块列表（用于参考，但只生成一个通用函数）
            block_type: 块类型
            
        Returns:
            Python 代码字符串
        """
        max_iterations = 3
        threshold_score = 80
        best_code: Optional[str] = None
        best_score = 0
        generated_code: str = ""
        
        for iteration in range(max_iterations):
            logger.info(f"🔄 [表格 Agent] 代码生成迭代 {iteration + 1}/{max_iterations}")
            
            # 生成代码
            generated_code = self._generate_single_iteration_code(blocks, block_type)
            
            # 调用评判器评估（将代码作为result字典传递）
            evaluation = self.critic.evaluate({"code": generated_code}, blocks=blocks, block_type=block_type)
            score = evaluation.get("score", 0)
            suggestions = evaluation.get("suggestions", [])
            
            logger.info(f"📊 [表格 Agent] 评判器评分: {score}/100")
            if suggestions:
                logger.info(f"💡 [表格 Agent] 改进建议: {suggestions}")
            
            # 记录最佳代码
            if score > best_score:
                best_score = score
                best_code = generated_code
            
            # 如果评分达到阈值，停止迭代
            if score >= threshold_score:
                logger.info(f"✓ [表格 Agent] 评分达到阈值 ({threshold_score})，停止迭代")
                return best_code or generated_code
            
            # 如果还有迭代次数，根据建议调整代码（目前占位实现）
            if iteration < max_iterations - 1:
                logger.info(f"⚠️ [表格 Agent] 评分未达阈值，将根据建议调整后重新生成")
                # TODO: 根据suggestions调整代码生成逻辑
        
        # 达到最大迭代次数，返回最佳代码
        logger.info(f"⚠️ [表格 Agent] 达到最大迭代次数 ({max_iterations})，返回最佳代码 (评分: {best_score})")
        return best_code if best_code else generated_code
    
    def _generate_single_iteration_code(self, blocks: List[Dict[str, Any]], block_type: str) -> str:
        """
        生成单次迭代的代码（内部方法）
        
        Args:
            blocks: 块列表
            block_type: 块类型
            
        Returns:
            Python 代码字符串
        """
        # 生成一个通用的处理函数（每个类型一个函数，多次调用）
        func_name = f"process_{block_type.lower()}_block"
        func_code = f'''def {func_name}(content: str) -> Dict[str, Any] | None:
    """
    处理 Table 块（通用函数，可处理任意Table块）
    
    Args:
        content: 块的原始文本内容（来自blocks.json）
        
    Returns:
        符合 Table output.json 格式的字典，如果表头为空则返回None（跳过此块）
    """
    import re
    
    result = {{
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }}
    
    # 将content按行分割（保留原始行结构）
    block_lines = content.split("\\n") if content else []
    
    # 解析表格
    # 表格特征：由+、-和|字符构成的多行网格
    # 顶部和底部分别由+和-组成的水平线包围
    # 所有内部行（表头和数据）都以|开始和结束，使用|分隔列
    table_row_pattern = re.compile(r'^\\s*\\|.*\\|.*\\|')
    # 表格分隔线：+---+ 或 +===+（表头和数据之间的分隔）
    # 注意：不要将分隔线误识别为两个表格，这是一个表格的一部分
    table_separator_pattern = re.compile(r'^[\\+\\-\\|=\\s]+$')
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置（特别是=分隔线，用于区分表头和数据）
            # 检查是否是=分隔线（表头和数据的分界）
            if '=' in stripped:
                separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列（以|开始和结束，使用|分隔列）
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
            # **关键规则**：分隔线之前的所有表格行都是表头，之后的是数据行
            # **重要**：即使数据行的第一列是数字，也不能将其误识别为表头！
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据（即使它看起来像表头，也必须作为数据行）
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况（块可能只包含表头部分）
                data_start_idx = len(table_rows)
            # **验证**：确保分隔线之后的行不被误识别为表头
            if data_start_idx == 0 and not header_rows:
                # 异常情况：有分隔线但没有表头行，可能是块不完整
                # 这种情况下，分隔线之后的所有行都应该是数据行
                # 但如果没有表头，我们需要使用第一行作为表头（避免column_i）
                # 这是一个边界情况，应该尽量避免
                if table_rows:
                    # 使用第一行作为表头（虽然不理想，但比column_i好）
                    header_rows = [table_rows[0][1]]
                    data_start_idx = 1
        else:
            # **警告**：没有 `=` 分隔线，使用启发式方法识别表头
            # **注意**：启发式方法容易出错，应尽量避免使用
            # **规则**：优先识别表头，避免使用默认列名
            # **重要**：如果第一行是纯数字，第二行也是数字，则第一行不是表头（可能是数据行）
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
        
        # **验证表头**：如果识别到的表头是纯数字，这是错误的！
        # 检查表头是否都是数字（这是数据行被误识别为表头的标志）
        if header_rows:
            all_headers_are_numeric = True
            for header_row in header_rows:
                for col in header_row:
                    col_stripped = col.strip() if col else ""
                    if col_stripped:
                        # 检查是否是纯数字（允许小数点、负号、空格）
                        col_clean = col_stripped.replace(".", "").replace("-", "").replace(" ", "")
                        if not col_clean.isdigit():
                            all_headers_are_numeric = False
                            break
                if not all_headers_are_numeric:
                    break
            
            # 如果表头都是数字，说明识别错误，需要重新识别
            if all_headers_are_numeric:
                # 错误：表头不能是纯数字！这通常是数据行被误识别为表头
                # 如果块中没有分隔线，或者分隔线位置错误，需要调整
                if separator_positions:
                    # 有分隔线但表头识别错误，可能是分隔线位置判断错误
                    # 尝试使用第一个分隔线之前的所有行作为表头
                    if len(separator_positions) > 0:
                        first_separator_idx = separator_positions[0]
                        header_rows = [cols for idx, cols in table_rows if idx < first_separator_idx]
                        # 重新检查
                        all_headers_are_numeric = True
                        for header_row in header_rows:
                            for col in header_row:
                                col_stripped = col.strip() if col else ""
                                if col_stripped:
                                    col_clean = col_stripped.replace(".", "").replace("-", "").replace(" ", "")
                                    if not col_clean.isdigit():
                                        all_headers_are_numeric = False
                                        break
                            if not all_headers_are_numeric:
                                break
                
                # 如果仍然是纯数字，说明块可能不完整（只有数据部分）
                # 这种情况下，我们不能生成有效的表头，应该返回空表头
                if all_headers_are_numeric:
                    # 块可能只包含数据部分，没有表头
                    # 这种情况下，我们无法正确识别表头，应该返回空表头
                    header_rows = []
                    data_start_idx = 0  # 所有行都是数据行
        
        # 合并多行表头（优化：处理嵌套表头，使用/拼接）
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
                # 多行表头：识别嵌套表头，使用/拼接不同层级
                # 识别跨列的表头（嵌套表头的第一级）
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                
                # 检测嵌套表头：检查是否有跨列的表头（单元格跨越多个列）
                # 通过检查相邻单元格是否为空来判断跨列
                header_levels = []
                for row_idx, row in enumerate(header_rows):
                    level = []
                    i = 0
                    while i < len(row):
                        cell = row[i].strip() if i < len(row) and row[i] else ""
                        if cell:
                            # 检查这个单元格是否跨越多列（通过检查后续空单元格）
                            span = 1
                            while i + span < len(row) and (not row[i + span] or not row[i + span].strip()):
                                span += 1
                            # 如果后续单元格在下一行有内容，说明这个单元格跨列
                            if row_idx < len(header_rows) - 1:
                                next_row = header_rows[row_idx + 1]
                                if i < len(next_row) and next_row[i] and next_row[i].strip():
                                    # 下一行同一位置有内容，说明当前单元格跨列
                                    pass
                            level.append((i, cell, span))
                            i += span
                        else:
                            level.append((i, "", 1))
                            i += 1
                    header_levels.append(level)
                
                # 按照列位置合并表头（使用/分隔不同层级）
                for col_idx in range(max_cols):
                    header_parts = []
                    for level_idx, level in enumerate(header_levels):
                        # 找到包含当前列的表头单元格
                        for start_col, cell, span in level:
                            if start_col <= col_idx < start_col + span:
                                if cell:
                                    header_parts.append(cell)
                                break
                    # 使用/拼接不同层级的表头
                    merged_header = " / ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{{col_idx+1}}")
                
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
        
        # **最终验证表头**：确保合并后的表头不是纯数字
        if result["headers"]:
            all_final_headers_numeric = True
            for header in result["headers"]:
                header_stripped = header.strip() if header else ""
                if header_stripped:
                    # 检查是否是纯数字（允许小数点、负号、空格、斜杠）
                    header_clean = header_stripped.replace(".", "").replace("-", "").replace(" ", "").replace("/", "")
                    if not header_clean.isdigit():
                        all_final_headers_numeric = False
                        break
            
            # 如果最终表头都是数字，这是错误的！应该返回空表头
            if all_final_headers_numeric:
                # 错误：表头不能是纯数字！返回空表头
                result["headers"] = []
                # 所有行都是数据行
                data_start_idx = 0
        
        # **关键检查**：如果表头为空，不需要转换，返回None
        if not result["headers"]:
            # 表头为空，无法正确转换，返回None表示跳过此块
            return None
        
        # 提取数据行（限制为前10行，确保格式正确）
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        # **限制输出**：只输出前10行数据，但表头必须完整
        max_data_rows = 10
        data_rows = data_rows[:max_data_rows]
        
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
        # 生成完整脚本（只有一个通用函数）
        code = f'''"""
Table 块处理脚本
自动生成：通用Table块处理函数（可处理任意Table块）
"""
from typing import Dict, Any, List

{func_code}
'''
        return code

    def _llm_optimize_tabular_code(self, base_code: str, analysis_result: Dict[str, Any]) -> str:
        """使用 LLM 优化表格格式代码"""
        # 加载输入格式指南和输出格式示例
        input_guide = _load_input_guide()
        output_example = _load_output_example()
        
        output_section = ""
        if output_example:
            output_section = f"""

## 期望的输出格式示例

生成的代码应该输出符合以下JSON格式的数据：

```json
{output_example}
```

**重要要求**：
- 必须严格按照上述格式输出JSON
- `blockType` 必须是 "Table"
- `headers` 必须是字符串数组，不能为空，不能是纯数字
- `rows` 必须是对象数组，每个对象的键必须对应 `headers` 中的列名
- 嵌套表头使用 `/` 分隔（如 "父表头/子表头"）
- 如果表头为空，应返回 `None`（跳过此块）
- 数据行限制为前10行
"""
        
        system_prompt = f"""{TABULAR_AGENT_SYSTEM_PROMPT}

## 输入格式规范

{input_guide}
{output_section}
"""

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
                from ...utils.token_counter import count_tokens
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
