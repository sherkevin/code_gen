"""
日志文件转 JSON 转换器（合并脚本）
自动生成：基于块拆分和合并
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

def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON
    根据块配置处理不同格式的块
    
    Args:
        input_path: 输入文件路径
        output_path: 输出 JSON 文件路径
    """
    import json
    import logging
    import os
    from pathlib import Path
    
    # 读取blocks JSON（从tmp目录）
    # 计算blocks_json路径：相对于当前脚本位置
    # 生成的脚本在 converters/by_name/{filename}/，需要找到 converters/tmp/
    # 方法1：尝试相对路径（从脚本位置向上找到tmp目录）
    current_script_dir = Path(__file__).parent.parent.parent / "converters" / "tmp"
    blocks_json_path_obj = current_script_dir / "blocks.json"
    
    if not blocks_json_path_obj.exists():
        # 方法2：如果相对路径不存在，尝试使用绝对路径
        try:
            blocks_json_path_obj = Path(r"/mnt/d/Brains/Career Brain/Company Flow/SMEE/ETL/ai-agents/code_gen/log/run_20251118_125242_FQGINE_DidnSidn_VofnChens_39540294_493204/blocks.json")
        except Exception:
            # 方法3：如果绝对路径也失败，尝试从项目根目录查找
            # 假设脚本在 converters/by_name/xxx/，需要找到 converters/tmp/
            # 从 __file__ 向上3级到项目根目录
            project_root = Path(__file__).parent.parent.parent.parent
            blocks_json_path_obj = project_root / "converters" / "tmp" / "blocks.json"
    
    blocks_json_path = str(blocks_json_path_obj)
    
    try:
        with open(blocks_json_path, "r", encoding="utf-8") as f:
            blocks_result = json.load(f)
        blocks = blocks_result.get("blocks", [])
    except Exception as e:
        logging.error(f"读取blocks JSON失败: {e}")
        raise
    
    # 初始化结果结构（符合templates/common/output.json格式）
    result = {
        "fileName": Path(input_path).name,
        "header": None,
        "sections": [],
    }
    
    # 块配置（按id排序）
    blocks_config = [
    {
        "id": 1,
        "start_line": 1,
        "end_line": 3,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 2,
        "start_line": 4,
        "end_line": 5,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 3,
        "start_line": 7,
        "end_line": 14,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 4,
        "start_line": 15,
        "end_line": 15,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 5,
        "start_line": 16,
        "end_line": 20,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 6,
        "start_line": 21,
        "end_line": 21,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 7,
        "start_line": 22,
        "end_line": 22,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 8,
        "start_line": 23,
        "end_line": 23,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 9,
        "start_line": 24,
        "end_line": 28,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 10,
        "start_line": 29,
        "end_line": 31,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 11,
        "start_line": 33,
        "end_line": 36,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 12,
        "start_line": 38,
        "end_line": 391,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 13,
        "start_line": 394,
        "end_line": 397,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 14,
        "start_line": 399,
        "end_line": 752,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 15,
        "start_line": 755,
        "end_line": 758,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 16,
        "start_line": 760,
        "end_line": 1113,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 17,
        "start_line": 1115,
        "end_line": 1121,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 18,
        "start_line": 1123,
        "end_line": 1126,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 19,
        "start_line": 1128,
        "end_line": 1479,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 20,
        "start_line": 1482,
        "end_line": 1485,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 21,
        "start_line": 1487,
        "end_line": 1838,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 22,
        "start_line": 1841,
        "end_line": 1844,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 23,
        "start_line": 1846,
        "end_line": 2197,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 24,
        "start_line": 2199,
        "end_line": 2205,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 25,
        "start_line": 2207,
        "end_line": 2207,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 26,
        "start_line": 2208,
        "end_line": 2208,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 27,
        "start_line": 2209,
        "end_line": 2210,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 28,
        "start_line": 2212,
        "end_line": 2544,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 29,
        "start_line": 2547,
        "end_line": 2547,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 30,
        "start_line": 2548,
        "end_line": 2548,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 31,
        "start_line": 2549,
        "end_line": 2550,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 32,
        "start_line": 2552,
        "end_line": 2884,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 33,
        "start_line": 2886,
        "end_line": 2892,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 34,
        "start_line": 2894,
        "end_line": 2894,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 35,
        "start_line": 2895,
        "end_line": 2895,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 36,
        "start_line": 2896,
        "end_line": 2897,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 37,
        "start_line": 2899,
        "end_line": 3246,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 38,
        "start_line": 3249,
        "end_line": 3249,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 39,
        "start_line": 3250,
        "end_line": 3250,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 40,
        "start_line": 3251,
        "end_line": 3252,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 41,
        "start_line": 3254,
        "end_line": 3601,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 42,
        "start_line": 3603,
        "end_line": 3609,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 43,
        "start_line": 3611,
        "end_line": 3614,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 44,
        "start_line": 3616,
        "end_line": 3969,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 45,
        "start_line": 3972,
        "end_line": 3975,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 46,
        "start_line": 3977,
        "end_line": 4330,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 47,
        "start_line": 4333,
        "end_line": 4336,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 48,
        "start_line": 4338,
        "end_line": 4691,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 49,
        "start_line": 4693,
        "end_line": 4699,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 50,
        "start_line": 4701,
        "end_line": 4704,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 51,
        "start_line": 4706,
        "end_line": 5060,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 52,
        "start_line": 5063,
        "end_line": 5066,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 53,
        "start_line": 5068,
        "end_line": 5422,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 54,
        "start_line": 5425,
        "end_line": 5428,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 55,
        "start_line": 5430,
        "end_line": 5784,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 56,
        "start_line": 5786,
        "end_line": 5792,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 57,
        "start_line": 5794,
        "end_line": 5794,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 58,
        "start_line": 5795,
        "end_line": 5795,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 59,
        "start_line": 5796,
        "end_line": 5797,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 60,
        "start_line": 5799,
        "end_line": 6131,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 61,
        "start_line": 6134,
        "end_line": 6134,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 62,
        "start_line": 6135,
        "end_line": 6135,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 63,
        "start_line": 6136,
        "end_line": 6137,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 64,
        "start_line": 6139,
        "end_line": 6471,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 65,
        "start_line": 6473,
        "end_line": 6479,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 66,
        "start_line": 6481,
        "end_line": 6481,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 67,
        "start_line": 6482,
        "end_line": 6482,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 68,
        "start_line": 6483,
        "end_line": 6484,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 69,
        "start_line": 6486,
        "end_line": 6835,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 70,
        "start_line": 6838,
        "end_line": 6838,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 71,
        "start_line": 6839,
        "end_line": 6839,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 72,
        "start_line": 6840,
        "end_line": 6841,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 73,
        "start_line": 6843,
        "end_line": 7192,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 74,
        "start_line": 7194,
        "end_line": 7199,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 75,
        "start_line": 7201,
        "end_line": 7201,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 76,
        "start_line": 7203,
        "end_line": 7203,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 77,
        "start_line": 7205,
        "end_line": 7205,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 78,
        "start_line": 7207,
        "end_line": 7208,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 79,
        "start_line": 7210,
        "end_line": 7210,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 80,
        "start_line": 7211,
        "end_line": 7212,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 81,
        "start_line": 7214,
        "end_line": 7214,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 82,
        "start_line": 7216,
        "end_line": 7218,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 83,
        "start_line": 7220,
        "end_line": 7220,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 84,
        "start_line": 7221,
        "end_line": 7221,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 85,
        "start_line": 7223,
        "end_line": 7223,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 86,
        "start_line": 7225,
        "end_line": 7228,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 87,
        "start_line": 7230,
        "end_line": 7230,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 88,
        "start_line": 7231,
        "end_line": 7231,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 89,
        "start_line": 7232,
        "end_line": 7232,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 90,
        "start_line": 7233,
        "end_line": 7233,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 91,
        "start_line": 7235,
        "end_line": 7235,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 92,
        "start_line": 7237,
        "end_line": 7239,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 93,
        "start_line": 7241,
        "end_line": 7241,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 94,
        "start_line": 7242,
        "end_line": 7242,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 95,
        "start_line": 7244,
        "end_line": 7244,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 96,
        "start_line": 7246,
        "end_line": 7249,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 97,
        "start_line": 7251,
        "end_line": 7251,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 98,
        "start_line": 7253,
        "end_line": 7253,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 99,
        "start_line": 7255,
        "end_line": 7255,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 100,
        "start_line": 7257,
        "end_line": 7258,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 101,
        "start_line": 7260,
        "end_line": 7260,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 102,
        "start_line": 7261,
        "end_line": 7261,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 103,
        "start_line": 7262,
        "end_line": 7262,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 104,
        "start_line": 7263,
        "end_line": 7263,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 105,
        "start_line": 7265,
        "end_line": 7265,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 106,
        "start_line": 7267,
        "end_line": 7269,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 107,
        "start_line": 7271,
        "end_line": 7271,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 108,
        "start_line": 7272,
        "end_line": 7272,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 109,
        "start_line": 7274,
        "end_line": 7274,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 110,
        "start_line": 7276,
        "end_line": 7279,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 111,
        "start_line": 7281,
        "end_line": 7281,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 112,
        "start_line": 7282,
        "end_line": 7282,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 113,
        "start_line": 7283,
        "end_line": 7283,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 114,
        "start_line": 7284,
        "end_line": 7284,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 115,
        "start_line": 7286,
        "end_line": 7286,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 116,
        "start_line": 7288,
        "end_line": 7290,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 117,
        "start_line": 7292,
        "end_line": 7292,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 118,
        "start_line": 7293,
        "end_line": 7293,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 119,
        "start_line": 7295,
        "end_line": 7295,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 120,
        "start_line": 7297,
        "end_line": 7300,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 121,
        "start_line": 7302,
        "end_line": 7302,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 122,
        "start_line": 7304,
        "end_line": 7304,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 123,
        "start_line": 7306,
        "end_line": 7306,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 124,
        "start_line": 7308,
        "end_line": 7309,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 125,
        "start_line": 7311,
        "end_line": 7311,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 126,
        "start_line": 7312,
        "end_line": 7312,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 127,
        "start_line": 7313,
        "end_line": 7313,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 128,
        "start_line": 7314,
        "end_line": 7314,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 129,
        "start_line": 7316,
        "end_line": 7316,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 130,
        "start_line": 7318,
        "end_line": 7320,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 131,
        "start_line": 7322,
        "end_line": 7322,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 132,
        "start_line": 7323,
        "end_line": 7323,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 133,
        "start_line": 7325,
        "end_line": 7325,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 134,
        "start_line": 7327,
        "end_line": 7330,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 135,
        "start_line": 7332,
        "end_line": 7332,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 136,
        "start_line": 7333,
        "end_line": 7333,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 137,
        "start_line": 7334,
        "end_line": 7334,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 138,
        "start_line": 7335,
        "end_line": 7335,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 139,
        "start_line": 7337,
        "end_line": 7337,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 140,
        "start_line": 7339,
        "end_line": 7341,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 141,
        "start_line": 7343,
        "end_line": 7343,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 142,
        "start_line": 7344,
        "end_line": 7344,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 143,
        "start_line": 7346,
        "end_line": 7346,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 144,
        "start_line": 7348,
        "end_line": 7351,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 145,
        "start_line": 7353,
        "end_line": 7353,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 146,
        "start_line": 7355,
        "end_line": 7355,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 147,
        "start_line": 7357,
        "end_line": 7357,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 148,
        "start_line": 7359,
        "end_line": 7360,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 149,
        "start_line": 7362,
        "end_line": 7362,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 150,
        "start_line": 7363,
        "end_line": 7363,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 151,
        "start_line": 7364,
        "end_line": 7364,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 152,
        "start_line": 7365,
        "end_line": 7365,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 153,
        "start_line": 7367,
        "end_line": 7367,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 154,
        "start_line": 7369,
        "end_line": 7371,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 155,
        "start_line": 7373,
        "end_line": 7373,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 156,
        "start_line": 7374,
        "end_line": 7374,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 157,
        "start_line": 7376,
        "end_line": 7376,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 158,
        "start_line": 7378,
        "end_line": 7381,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 159,
        "start_line": 7383,
        "end_line": 7383,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 160,
        "start_line": 7384,
        "end_line": 7384,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 161,
        "start_line": 7385,
        "end_line": 7385,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 162,
        "start_line": 7386,
        "end_line": 7386,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 163,
        "start_line": 7388,
        "end_line": 7388,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 164,
        "start_line": 7390,
        "end_line": 7392,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 165,
        "start_line": 7394,
        "end_line": 7394,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    },
    {
        "id": 166,
        "start_line": 7395,
        "end_line": 7395,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block"
    },
    {
        "id": 167,
        "start_line": 7397,
        "end_line": 7397,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 168,
        "start_line": 7399,
        "end_line": 7402,
        "block_type": "Table",
        "handler_func": "process_table_block"
    },
    {
        "id": 169,
        "start_line": 7404,
        "end_line": 7405,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block"
    }
]
    
    # 按块处理
    block_results = {}
    sections_map = {}  # section_id -> section数据
    
    for block_config in blocks_config:
        block_id = block_config["id"]
        block_type = block_config["block_type"]
        
        # 从blocks JSON中获取该块的content
        block_meta = next((b for b in blocks if b.get("id") == block_id), None)
        if not block_meta:
            logging.warning(f"未找到块 {block_id} 的元数据，跳过")
            continue
        
        block_content = block_meta.get("content", "")
        if not block_content:
            logging.warning(f"块 {block_id} 的content为空，跳过")
            continue
        
        # 调用对应的处理函数（每个类型一个函数）
        try:
            block_result = None
            handler_func_name = block_config["handler_func"]
            
            # 从globals获取函数（函数已在前面定义）
            handler_func = globals().get(handler_func_name)
            
            if handler_func and callable(handler_func):
                # 直接传递content，而不是lines/start_line/end_line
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
            
            # 获取section信息（block_meta已经在前面查找过了）
            section_meta = block_meta.get("section_metadata", {})
            section_id = section_meta.get("section_id", 1)  # 默认section_id=1（文件开头）
            
            if section_id not in sections_map:
                sections_map[section_id] = {
                    "id": section_id,  # section ID（全局唯一，从1开始递增）
                    "sectionTitle": section_meta.get("section_title") or "",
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
