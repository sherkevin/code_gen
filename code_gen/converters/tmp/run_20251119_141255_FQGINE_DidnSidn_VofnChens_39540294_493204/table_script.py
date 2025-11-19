"""
Table 块处理脚本
自动生成：通用Table块处理函数（可处理任意Table块）
"""
from typing import Dict, Any, List

def process_table_block(content: str) -> Dict[str, Any] | None:
    """
    处理 Table 块（通用函数，可处理任意Table块）
    
    Args:
        content: 块的原始文本内容（来自blocks.json）
        
    Returns:
        符合 Table output.json 格式的字典，如果表头为空则返回None（跳过此块）
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 将content按行分割（保留原始行结构）
    block_lines = content.split("\n") if content else []
    
    # 解析表格
    # 表格特征：由+、-和|字符构成的多行网格
    # 顶部和底部分别由+和-组成的水平线包围
    # 所有内部行（表头和数据）都以|开始和结束，使用|分隔列
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    # 表格分隔线：+---+ 或 +===+（表头和数据之间的分隔）
    # 注意：不要将分隔线误识别为两个表格，这是一个表格的一部分
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')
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
                        cleaned_headers.append(f"Col{i+1}")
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
                        merged_headers.append(f"Col{col_idx+1}")
                
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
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
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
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
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
    return result

