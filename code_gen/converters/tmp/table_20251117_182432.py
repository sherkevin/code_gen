"""
Table 块处理脚本
自动生成：处理 96 个 Table 块
"""
from typing import Dict, Any, List

def process_table_block_11(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 11
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_12(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 12
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_13(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 13
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_14(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 14
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_15(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 15
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_16(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 16
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_17(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 17
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_18(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 18
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_19(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 19
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_21(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 21
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_22(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 22
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_23(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 23
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_24(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 24
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_25(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 25
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_26(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 26
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_27(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 27
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_28(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 28
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_29(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 29
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_32(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 32
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_33(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 33
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_35(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 35
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_36(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 36
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_39(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 39
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_40(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 40
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_42(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 42
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_43(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 43
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_45(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 45
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_46(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 46
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_47(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 47
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_48(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 48
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_49(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 49
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_50(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 50
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_51(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 51
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_52(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 52
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_53(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 53
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_55(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 55
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_56(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 56
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_57(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 57
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_58(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 58
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_59(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 59
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_60(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 60
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_61(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 61
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_62(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 62
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_63(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 63
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_66(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 66
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_67(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 67
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_69(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 69
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_70(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 70
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_73(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 73
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_74(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 74
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_76(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 76
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_77(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 77
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_80(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 80
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_81(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 81
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_82(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 82
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_85(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 85
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_86(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 86
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_89(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 89
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_90(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 90
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_95(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 95
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_96(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 96
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_99(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 99
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_100(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 100
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_102(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 102
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_103(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 103
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_104(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 104
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_109(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 109
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_110(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 110
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_113(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 113
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_114(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 114
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_119(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 119
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_120(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 120
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_123(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 123
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_124(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 124
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_126(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 126
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_127(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 127
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_128(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 128
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_133(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 133
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_134(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 134
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_137(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 137
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_138(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 138
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_143(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 143
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_144(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 144
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_147(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 147
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_148(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 148
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_150(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 150
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_151(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 151
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_152(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 152
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_157(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 157
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_158(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 158
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_161(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 161
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_162(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 162
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_167(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 167
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_168(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 168
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_171(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 171
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

def process_table_block_172(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 172
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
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
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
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

