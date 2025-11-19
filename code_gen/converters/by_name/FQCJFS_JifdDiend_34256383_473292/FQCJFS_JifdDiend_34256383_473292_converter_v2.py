"""
日志文件转 JSON 转换器（合并脚本）
自动生成：基于块拆分和合并
适用于同一类文件格式的所有文件
"""
from typing import Dict, Any, List
import re

# ========== 公共函数 ==========
# 无公共函数

# ========== 块处理函数 ==========

# KeyValues 块处理函数
def process_keyvalues_block(content: str) -> Dict[str, Any]:
    """
    处理 KeyValues 块（通用函数，可处理任意KeyValues块）
    
    Args:
        content: 块的原始文本内容（来自blocks.json）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 将content按行分割（保留原始行结构）
    block_lines = content.split("\n") if content else []
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result


# Table 块处理函数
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


# DescriptiveText 块处理函数
def process_descriptivetext_block(content: str) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块（通用函数，可处理任意DescriptiveText块）
    
    Args:
        content: 块的原始文本内容（来自blocks.json）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 将content按行分割（保留原始行结构）
    block_lines = content.split("\n") if content else []
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

# ========== 块拆分函数 ==========

def split_block(file_path: str) -> List[Dict[str, Any]]:
    """
    识别文件中的块并生成块配置
    
    该函数基于文件格式规则动态识别块，适用于同一类文件格式的所有文件。
    
    Args:
        file_path: 输入文件路径
        
    Returns:
        blocks_config列表，格式：
        [
            {
                "id": int,
                "start_line": int,
                "end_line": int,
                "block_type": str,  # "KeyValues" | "Table" | "DescriptiveText"
                "handler_func": str  # "process_keyvalues_block" | "process_table_block" | "process_descriptivetext_block"
            },
            ...
        ]
    """
    import re
    from typing import List, Dict, Any
    
    # 读取文件所有行
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        all_lines = f.readlines()
    
    # 识别section边界
    section_map = {}
    current_section_id = 1
    current_section = {
        "section_title": None,
        "section_separator_line": None,
        "section_id": current_section_id,
    }
    
    # Section分隔符模式：+---+格式，但不包含|字符
    section_separator_pattern = re.compile(r'^\+[-=]{10,}(\+[-=]{10,})*\+?\s*$')
    
    for i, line in enumerate(all_lines, 1):  # 1-based
        stripped = line.strip()
        
        # 如果包含|字符，这是表格的一部分，不是section分隔符
        if '|' in stripped:
            section_map[i] = current_section
        elif section_separator_pattern.match(stripped):
            # 创建新section
            current_section_id += 1
            current_section = {
                "section_title": None,
                "section_separator_line": i,
                "section_id": current_section_id,
            }
            section_map[i] = current_section
        elif len(stripped) > 10:
            # 检查其他类型的分隔符
            separator_chars = sum(1 for c in stripped if c in "-=+")
            if separator_chars >= len(stripped) * 0.5 and '|' not in stripped:
                # 提取section标题
                title_match = re.search(r"[-=+]{3,}\s*([^-=+]+?)\s*[-=+]{3,}", stripped)
                if title_match:
                    section_title = title_match.group(1).strip()
                    current_section_id += 1
                    current_section = {
                        "section_title": section_title,
                        "section_separator_line": i,
                        "section_id": current_section_id,
                    }
                    section_map[i] = current_section
                else:
                    current_section_id += 1
                    current_section = {
                        "section_title": None,
                        "section_separator_line": i,
                        "section_id": current_section_id,
                    }
                    section_map[i] = current_section
            else:
                section_map[i] = current_section
        else:
            section_map[i] = current_section
    
    def detect_line_format(line: str) -> str:
        """检测单行的格式类型"""
        stripped = line.strip()
        
        if not stripped:
            return "description"
        
        # 优先检测：如果包含|字符，可能是表格的一部分
        if '|' in stripped:
            if ('+' in stripped or '-' in stripped or '=' in stripped) and stripped.count('|') >= 2:
                return "tabular"
            elif stripped.count('|') >= 2:
                return "tabular"
        
        # 检测表格分隔线（=分隔线，包含|字符）
        if stripped.startswith(("+", "-", "=")) and '|' in stripped:
            if stripped.count('=') >= len(stripped) * 0.3 and stripped.count('|') >= 2:
                return "tabular"
        
        # Section分割线：不包含|字符的纯分隔符
        if stripped.startswith(("+", "-", "=", "#")) and '|' not in stripped:
            return "description"
        
        # 检测键值对
        colon_pos = stripped.find(":")
        equal_pos = stripped.find("=")
        
        # 检测冒号分隔的键值对
        if colon_pos > 0:
            before_colon = stripped[:colon_pos].strip()
            after_colon = stripped[colon_pos+1:].strip()
            
            if len(before_colon) > 0 and len(after_colon) > 0:
                if re.search(r"[A-Za-z0-9]", before_colon):
                    return "key_value"
        
        # 检测等号分隔的键值对
        if equal_pos > 0:
            before_equal = stripped[:equal_pos].strip()
            after_equal = stripped[equal_pos+1:].strip()
            
            if len(before_equal) > 0 and len(after_equal) > 0:
                if re.search(r"[A-Za-z0-9]", before_equal):
                    return "key_value"
        
        # 检测表格（兜底）
        table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
        if table_row_pattern.match(stripped):
            return "tabular"
        
        # 检测其他表格分隔符
        separators = ["\t", ",", ";"]
        for sep in separators:
            parts = stripped.split(sep)
            if len(parts) >= 3:
                if all(len(p.strip()) > 0 for p in parts[:3]):
                    return "tabular"
        
        # 默认描述性文本
        return "description"
    
    def format_to_block_type(format_type: str) -> str:
        """将格式类型转换为blockType"""
        mapping = {
            "key_value": "KeyValues",
            "tabular": "Table",
            "description": "DescriptiveText",
        }
        return mapping.get(format_type, "DescriptiveText")
    
    # 按格式拆分块
    blocks_config = []
    current_block = None
    block_id = 0
    
    for i, line in enumerate(all_lines, 1):  # 1-based
        stripped = line.strip()
        
        # 检测当前行的格式类型
        line_format = detect_line_format(line)
        
        # 检查是否是分隔符行
        is_separator = False
        is_table_separator = False
        
        # 优先检查：如果当前块是Table类型，且当前行是表格分隔线，继续添加到当前块
        if (current_block and 
            current_block["block_type"] == "Table" and
            len(stripped) > 10):
            separator_chars = sum(1 for c in stripped if c in "-=+")
            if separator_chars >= len(stripped) * 0.5:
                if (stripped.count('=') >= len(stripped) * 0.3 and '|' in stripped):
                    if i < len(all_lines):
                        next_line = all_lines[i].strip()
                        if '|' in next_line and next_line.count('|') >= 2:
                            is_table_separator = True
                    if not is_table_separator and stripped.count('=') >= len(stripped) * 0.3 and '|' in stripped:
                        is_table_separator = True
                    
                    if is_table_separator:
                        current_block["end_line"] = i
                        continue
        
        # 检查是否是其他分隔符行
        if len(stripped) > 10:
            separator_chars = sum(1 for c in stripped if c in "-=+")
            if separator_chars >= len(stripped) * 0.5:
                if '|' in stripped:
                    if current_block and current_block["block_type"] == "Table":
                        current_block["end_line"] = i
                        continue
                    is_separator = False
                else:
                    is_separator = True
                
                if is_separator and not is_table_separator:
                    if current_block:
                        current_block["end_line"] = i - 1
                        blocks_config.append(current_block)
                        current_block = None
                    continue
        
        # 获取当前行的section信息
        section_info = section_map.get(i)
        if section_info is None:
            section_info = {
                "section_title": None,
                "section_separator_line": None,
                "section_id": 1,
            }
        
        # 特殊处理：如果当前块是Table类型，且当前行也是表格行，继续添加到当前块
        if (current_block and 
            current_block["block_type"] == "Table" and
            (line_format == "tabular" or is_table_separator)):
            current_block["end_line"] = i
            continue
        
        # 如果格式变化或section变化，创建新块
        is_title_line = False
        if line_format == "description" and stripped.endswith(":"):
            if i < len(all_lines):
                next_line = all_lines[i].strip()
                next_format = detect_line_format(next_line)
                if next_format == "key_value":
                    is_title_line = True
                    line_format = "key_value"
        
        should_split = False
        if current_block is None:
            should_split = False
        elif current_block["block_type"] != format_to_block_type(line_format):
            if (current_block["block_type"] == "KeyValues" and 
                is_title_line and 
                line_format == "key_value"):
                should_split = False
            else:
                should_split = True
        elif current_block.get("section_id", 1) != section_info.get("section_id", 1):
            if (current_block["block_type"] == "Table" and 
                line_format == "tabular"):
                should_split = False
            else:
                should_split = True
        else:
            should_split = False
        
        if current_block is None:
            block_id += 1
            block_type = format_to_block_type(line_format)
            if block_type == "KeyValues":
                handler_func = "process_keyvalues_block"
            elif block_type == "Table":
                handler_func = "process_table_block"
            else:
                handler_func = "process_descriptivetext_block"
            current_block = {
                "id": block_id,
                "start_line": i,
                "end_line": i,
                "block_type": block_type,
                "handler_func": handler_func,
                "section_id": section_info.get("section_id", 1),
            }
        elif should_split:
            current_block["end_line"] = i - 1
            blocks_config.append(current_block)
            
            block_id += 1
            block_type = format_to_block_type(line_format)
            if block_type == "KeyValues":
                handler_func = "process_keyvalues_block"
            elif block_type == "Table":
                handler_func = "process_table_block"
            else:
                handler_func = "process_descriptivetext_block"
            current_block = {
                "id": block_id,
                "start_line": i,
                "end_line": i,
                "block_type": block_type,
                "handler_func": handler_func,
                "section_id": section_info.get("section_id", 1),
            }
        else:
            current_block["end_line"] = i
    
    # 保存最后一个块
    if current_block:
        blocks_config.append(current_block)
    
    return blocks_config


def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON
    根据块配置处理不同格式的块
    
    该函数适用于同一类文件格式的所有文件，通过split_block函数动态识别块。
    
    Args:
        input_path: 输入文件路径
        output_path: 输出 JSON 文件路径
    """
    import json
    import logging
    import os
    from pathlib import Path
    
    # 调用split_block函数动态生成块配置
    blocks_config = split_block(input_path)
    
    # 读取文件内容
    with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
        all_lines = f.readlines()
    
    # 初始化结果结构（符合templates/common/output.json格式）
    result = {
        "fileName": Path(input_path).name,
        "header": None,
        "sections": [],
    }
    
    # 按块处理
    block_results = {}
    sections_map = {}  # section_id -> section数据
    
    for block_config in blocks_config:
        block_id = block_config["id"]
        start_line = block_config["start_line"]
        end_line = block_config["end_line"]
        block_type = block_config["block_type"]
        section_id = block_config.get("section_id", 1)
        
        # 从文件中提取块内容（1-based到0-based转换）
        block_content_lines = all_lines[start_line - 1:end_line]
        block_content = "\n".join(line.rstrip("\n\r") for line in block_content_lines)
        
        if not block_content.strip():
            logging.warning(f"块 {block_id} 的content为空，跳过")
            continue
        
        # 调用对应的处理函数（每个类型一个函数）
        try:
            block_result = None
            handler_func_name = block_config["handler_func"]
            
            # 从globals获取函数（函数已在前面定义）
            handler_func = globals().get(handler_func_name)
            
            if handler_func and callable(handler_func):
                # 直接传递content
                block_result = handler_func(block_content)
            else:
                logging.warning(f"未找到处理函数 {handler_func_name}")
                continue
            
            # **关键检查**：如果block_result为None，或者对于Table类型，如果headers为空，跳过此块
            if not block_result:
                logging.info(f"跳过块 {block_id}（处理函数返回None）")
                continue
            
            # 对于Table类型，检查headers是否为空
            if block_result.get("blockType") == "Table":
                headers = block_result.get("headers", [])
                if not headers:
                    logging.info(f"跳过块 {block_id}（Table类型但headers为空）")
                    continue
            
            block_result["id"] = block_id
            block_results[block_id] = block_result
            
            # 构建section信息
            if section_id not in sections_map:
                sections_map[section_id] = {
                    "id": section_id,  # section ID（全局唯一，从1开始递增）
                    "sectionTitle": "",  # split_block函数中section_title信息未保留，设为空
                    "blocks": [],
                }
            
            sections_map[section_id]["blocks"].append(block_result)
        
        except Exception as e:
            logging.error(f"处理块 {block_id} 时出错: {e}")
            continue
    
    # 构建最终结果
    # 第一个KeyValues块作为header
    for block_id in sorted(block_results.keys()):
        block_result = block_results[block_id]
        if block_result.get("blockType") == "KeyValues" and result["header"] is None:
            result["header"] = {
                "blockType": "KeyValues",
                "title": "Report Header",
                "data": block_result.get("data", {}),
            }
            # 从sections中移除这个块
            for section in sections_map.values():
                section["blocks"] = [b for b in section["blocks"] if b.get("id") != block_id]
            break
    
    # 添加sections（按section_id排序，section_id从1开始）
    for section_id in sorted(sections_map.keys()):
        result["sections"].append(sections_map[section_id])
    
    # 输出到stdout和文件
    try:
        json_output = json.dumps(result, ensure_ascii=False, indent=2)
        print(json_output)
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        
        logging.info(f"成功转换到 {output_path}")
    except Exception as e:
        logging.error(f"写入 JSON 文件时出错: {e}")
        raise


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="将日志文件转换为 JSON 格式",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("input", help="输入日志文件路径")
    parser.add_argument("output", help="输出 JSON 文件路径")
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="启用详细输出",
    )
    
    args = parser.parse_args()
    
    if args.verbose:
        import logging
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        convert_to_json(args.input, args.output)
        print(f"转换完成: {args.input} -> {args.output}")
    except Exception as e:
        import logging
        logging.error(f"转换失败: {e}")
        import sys
        sys.exit(1)


if __name__ == "__main__":
    import logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    main()
