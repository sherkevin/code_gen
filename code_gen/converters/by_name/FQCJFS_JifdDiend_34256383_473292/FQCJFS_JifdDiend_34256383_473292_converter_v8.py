"""
日志文件转 JSON 转换器（合并脚本）
自动生成：基于块拆分和合并
适用于同一类文件格式的所有文件
"""
from typing import Dict, Any, List
from typing import Dict, Any, List, Tuple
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
    def _parse_horizontal_lines(lines: List[str]) -> List[Tuple[int, int]]:
        """解析分隔线，返回每列的起止索引"""
        column_spans = []
        for line in lines:
            if line.startswith('+') and ('-' in line or '=' in line):
                spans = []
                start = None
                for i, char in enumerate(line):
                    if char == '+':
                        if start is not None:
                            spans.append((start, i))
                        start = i
                column_spans.append(spans)
        # 所有分隔线的列跨度应一致，取第一条分隔线即可
        return column_spans[0] if column_spans else []

    def _extract_logical_rows(lines: List[str], column_spans: List[Tuple[int, int]]) -> List[List[str]]:
        """提取逻辑行，按列切片并合并多行单元格"""
        logical_rows = []
        current_row = [''] * len(column_spans)

        for line in lines:
            if line.startswith('+'):  # 分隔线表示逻辑行结束
                if any(current_row):  # 忽略空行
                    logical_rows.append(current_row)
                current_row = [''] * len(column_spans)
            else:
                for idx, (start, end) in enumerate(column_spans):
                    cell_content = line[start + 1:end].strip()
                    current_row[idx] += (' ' + cell_content).strip()

        # 添加最后一行（如果存在）
        if any(current_row):
            logical_rows.append(current_row)

        return logical_rows

    def _is_valid_header(headers: List[str]) -> bool:
        """验证表头是否有效（不能是纯数字）"""
        return not all(re.match(r'^-?\d+(\.\d+)?$', header.strip()) for header in headers if header.strip())

    def _build_headers(logical_rows: List[List[str]]) -> List[str]:
        """构建最终表头，支持多级表头拼接"""
        header_levels = []
        for row in logical_rows:
            header_levels.append(row)

        max_cols = max(len(row) for row in header_levels)
        final_headers = []
        for col_idx in range(max_cols):
            parts = []
            for level in header_levels:
                if col_idx < len(level) and level[col_idx].strip():
                    parts.append(level[col_idx].strip())
            final_headers.append(" / ".join(parts) if parts else f"Col{col_idx + 1}")
        return final_headers

    def _build_data_rows(logical_rows: List[List[str]], headers: List[str]) -> List[Dict[str, str]]:
        """构建数据行，限制输出前10行"""
        data_rows = []
        for row in logical_rows:
            data_row = {}
            for idx, header in enumerate(headers):
                value = row[idx].strip() if idx < len(row) else ''
                data_row[header] = value
            data_rows.append(data_row)
            if len(data_rows) >= 10:  # 限制输出前10行
                break
        return data_rows

    # 主逻辑开始
    lines = content.splitlines()
    column_spans = _parse_horizontal_lines(lines)
    if not column_spans:
        return None  # 无法解析列跨度

    logical_rows = _extract_logical_rows(lines, column_spans)

    # 查找表头和数据分隔线
    header_end_index = -1
    for i, line in enumerate(lines):
        if line.startswith('+') and '=' in line:
            header_end_index = i
            break

    if header_end_index == -1:
        return None  # 未找到表头分隔线

    # 提取表头和数据行
    header_rows = logical_rows[:header_end_index]
    data_rows = logical_rows[header_end_index + 1:]

    # 构建表头
    headers = _build_headers(header_rows)
    if not _is_valid_header(headers):
        return None  # 表头无效

    # 构建数据行
    rows = _build_data_rows(data_rows, headers)

    # 返回结果
    return {
        "blockType": "Table",
        "title": None,
        "headers": headers,
        "rows": rows,
        "id": 1
    }

def _parse_horizontal_lines(lines: List[str]) -> List[Tuple[int, int]]:
        """解析分隔线，返回每列的起止索引"""
        column_spans = []
        for line in lines:
            if line.startswith('+') and ('-' in line or '=' in line):
                spans = []
                start = None
                for i, char in enumerate(line):
                    if char == '+':
                        if start is not None:
                            spans.append((start, i))
                        start = i
                column_spans.append(spans)
        # 所有分隔线的列跨度应一致，取第一条分隔线即可
        return column_spans[0] if column_spans else []

def _extract_logical_rows(lines: List[str], column_spans: List[Tuple[int, int]]) -> List[List[str]]:
        """提取逻辑行，按列切片并合并多行单元格"""
        logical_rows = []
        current_row = [''] * len(column_spans)

        for line in lines:
            if line.startswith('+'):  # 分隔线表示逻辑行结束
                if any(current_row):  # 忽略空行
                    logical_rows.append(current_row)
                current_row = [''] * len(column_spans)
            else:
                for idx, (start, end) in enumerate(column_spans):
                    cell_content = line[start + 1:end].strip()
                    current_row[idx] += (' ' + cell_content).strip()

        # 添加最后一行（如果存在）
        if any(current_row):
            logical_rows.append(current_row)

        return logical_rows

def _is_valid_header(headers: List[str]) -> bool:
        """验证表头是否有效（不能是纯数字）"""
        return not all(re.match(r'^-?\d+(\.\d+)?$', header.strip()) for header in headers if header.strip())

def _build_headers(logical_rows: List[List[str]]) -> List[str]:
        """构建最终表头，支持多级表头拼接"""
        header_levels = []
        for row in logical_rows:
            header_levels.append(row)

        max_cols = max(len(row) for row in header_levels)
        final_headers = []
        for col_idx in range(max_cols):
            parts = []
            for level in header_levels:
                if col_idx < len(level) and level[col_idx].strip():
                    parts.append(level[col_idx].strip())
            final_headers.append(" / ".join(parts) if parts else f"Col{col_idx + 1}")
        return final_headers

def _build_data_rows(logical_rows: List[List[str]], headers: List[str]) -> List[Dict[str, str]]:
        """构建数据行，限制输出前10行"""
        data_rows = []
        for row in logical_rows:
            data_row = {}
            for idx, header in enumerate(headers):
                value = row[idx].strip() if idx < len(row) else ''
                data_row[header] = value
            data_rows.append(data_row)
            if len(data_rows) >= 10:  # 限制输出前10行
                break
        return data_rows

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
