"""
代码生成工具：基于分析结果生成 Python 代码
"""
import json
from typing import Dict, Any, List


def generate_code_template(
    analysis: Dict[str, Any],
    pattern_info: Dict[str, Any],
) -> str:
    """
    生成 Python 代码模板
    
    Args:
        analysis: 文件分析结果
        pattern_info: 模式检测结果
        
    Returns:
        Python 代码字符串
    """
    # 确定主要模式类型
    pattern_type = pattern_info.get("pattern_type", "unknown")
    
    # 根据模式类型生成相应代码
    if pattern_type == "key_value":
        return _generate_key_value_parser(analysis, pattern_info)
    elif pattern_type == "tabular":
        return _generate_tabular_parser(analysis, pattern_info)
    elif pattern_type == "hierarchical":
        return _generate_hierarchical_parser(analysis, pattern_info)
    elif pattern_type == "mixed":
        return _generate_mixed_parser(analysis, pattern_info)
    else:
        return _generate_generic_parser(analysis, pattern_info)


def _generate_key_value_parser(analysis: Dict[str, Any], pattern_info: Dict[str, Any]) -> str:
    """生成键值对解析器代码"""
    code = '''"""
日志文件转 JSON 转换器
自动生成：基于键值对模式检测
"""
import argparse
import json
import logging
import re
import sys
from typing import Dict, Any, List


def setup_logging():
    """配置日志"""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def parse_key_value_line(line: str) -> Dict[str, str]:
    """
    解析键值对行（支持一行中包含多个键值对）
    保留完整的键名，不简化
    
    Args:
        line: 输入行
        
    Returns:
        键值对字典，键名保留完整（可能包含空格）
    """
    line = line.strip()
    if not line or line.startswith(("+", "-", "=", "#")):
        return {}
    
    result = {}
    
    # 改进的方法：支持完整键名（可能包含空格）
    # 模式1：key: value 或 key=value（键名可能包含空格）
    # 模式2：key    value（多个空格分隔）
    
    # 首先尝试匹配包含空格的完整键名
    # 键名可以是字母、数字、下划线、空格的组合，但必须以字母或下划线开头
    # 值可以是任何内容，直到下一个键或行尾
    full_key_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*(.+?)(?=\s+[A-Za-z_][A-Za-z0-9_\s]*\s*[:=]|$)")
    full_key_matches = list(full_key_pattern.finditer(line))
    
    if full_key_matches:
        # 使用完整键名模式
        for i, match in enumerate(full_key_matches):
            key = match.group(1).strip()  # 保留完整键名，但去除首尾空格
            value = match.group(2).strip()
            # 清理值：去除两端的 | 符号和多余空格
            value = value.strip("|").strip()
            
            if key and value:
                result[key] = value
    else:
        # 回退到简单键名模式（不包含空格）
        key_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)\s*[:=]\s*")
        key_matches = list(key_pattern.finditer(line))
        
        if key_matches:
            for i, match in enumerate(key_matches):
                key = match.group(1)
                value_start = match.end()
                
                if i + 1 < len(key_matches):
                    value_end = key_matches[i + 1].start()
                else:
                    value_end = len(line)
                
                value = line[value_start:value_end].strip()
                value = value.strip("|").strip()
                
                if key and value:
                    result[key] = value
    
    return result


def parse_tabular_line(line: str) -> List[str]:
    """
    解析表格行（用 | 分隔的列）
    保留所有列，包括空列（第一列可能是空的）
    
    Args:
        line: 输入行
        
    Returns:
        列列表（包括空列），如果不是表格格式则返回空列表
    """
    line = line.strip()
    if not line or line.startswith(("+", "-", "=")):
        return []
    
    # 严格的表格格式检测：必须以 | 开头和结尾，且不包含键值对特征（:）
    # 这样可以避免将键值对行（如 "key: value |8.9|"）误识别为表格
    if line.startswith("|") and line.endswith("|"):
        # 检查是否包含键值对特征（冒号），如果有则不是表格
        # 简单的检查：如果行中包含 ":" 且前面有字母，可能是键值对
        if ":" in line:
            # 检查冒号前是否有字母（键的特征）
            colon_pos = line.find(":")
            if colon_pos > 0:
                before_colon = line[:colon_pos].strip()
                # 如果冒号前有字母开头的单词，可能是键值对，不是表格
                if re.search(r"[A-Za-z_][A-Za-z0-9_]*\s*$", before_colon):
                    return []
        
        # 移除首尾的 |，但保留所有列（包括空列）
        content = line[1:-1]
        
        # 按 | 分割，保留所有列（包括空列）
        if "|" in content:
            # 直接分割，保留空字符串
            columns = [col.strip() for col in content.split("|")]
        else:
            # 如果没有 |，可能是固定宽度列（用多个空格分隔）
            # 使用正则表达式分割多个空格（至少2个空格）
            columns = [col.strip() for col in re.split(r"\s{2,}", content)]
        
        # 返回所有列，包括空列
        if len(columns) >= 1:
            return columns
    
    # 检查是否包含多个 | 分隔符（但不以 | 开头）
    # 这种情况下也要排除键值对特征
    if "|" in line and line.count("|") >= 2:
        # 检查键值对特征
        if ":" in line:
            colon_pos = line.find(":")
            if colon_pos > 0:
                before_colon = line[:colon_pos].strip()
                if re.search(r"[A-Za-z_][A-Za-z0-9_]*\s*$", before_colon):
                    return []
        # 保留所有列，包括空列
        parts = [col.strip() for col in line.split("|")]
        if len(parts) >= 2:
            return parts
    
    return []


def extract_title_from_separator(line: str) -> str:
    """
    从分隔符行中提取标题
    
    例如：
    - `-------------------- Izkp Ahtpm Tlbnshvmni --------------------` -> `Izkp Ahtpm Tlbnshvmni`
    """
    stripped = line.strip()
    separator_chars = set("+-=")
    
    # 找到第一个非分隔符字符的位置
    start = 0
    for i, char in enumerate(stripped):
        if char not in separator_chars:
            start = i
            break
    
    # 找到最后一个非分隔符字符的位置
    end = len(stripped)
    for i in range(len(stripped) - 1, -1, -1):
        if stripped[i] not in separator_chars:
            end = i + 1
            break
    
    if start >= end:
        return ""
    
    title = stripped[start:end].strip()
    return title if title and not all(c in separator_chars for c in title) else ""


def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON
    保留节段信息、表格标题、结尾文本等语义信息
    
    Args:
        input_path: 输入文件路径
        output_path: 输出 JSON 文件路径
    """
    result = {
        "metadata": {
            "source_file": input_path,
            "total_lines": 0,
            "parsed_lines": 0,
            "key_value_pairs": 0,
            "tables_count": 0,
            "sections_count": 0,
        },
        "sections": [],  # 节段信息
        "data": [],  # 键值对数据
        "tables": [],  # 表格数据（结构化）
        "footer": "",  # 结尾文本
    }
    
    current_section = None
    current_table = None
    table_headers = None
    table_title = None  # 表格标题
    table_description = []  # 表格说明文字
    lines_buffer = []  # 用于存储所有行，以便提取结尾文本
    
    try:
        with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
            lines_buffer = f.readlines()
        
        for line_num, line in enumerate(lines_buffer, 1):
            result["metadata"]["total_lines"] += 1
            stripped = line.strip()
            original_line = line.rstrip("\n\r")
            
            # 检测节段分隔符（可能包含标题）
            separator_chars = set("+-=")
            if len(stripped) >= 10 and all(c in separator_chars for c in stripped[:10]):
                # 提取分隔符中的标题
                section_title = extract_title_from_separator(stripped)
                
                # 保存当前节段
                if current_section:
                    result["sections"].append(current_section)
                    result["metadata"]["sections_count"] += 1
                
                # 保存当前表格（如果有）
                if current_table and current_table.get("rows"):
                    result["tables"].append(current_table)
                    result["metadata"]["tables_count"] += 1
                    current_table = None
                    table_headers = None
                    table_title = None
                    table_description = []
                
                # 开始新节段
                current_section = {
                    "line": line_num,
                    "separator": stripped,
                    "title": section_title if section_title else None,
                    "content": [],
                }
                continue
            
            # 如果当前在节段中，记录内容
            if current_section:
                current_section["content"].append(original_line)
            
            # 检测表格标题/说明（在表格之前的文本行）
            # 如果当前行不是键值对、不是表格，且包含字母，可能是表格标题或说明
            if not current_table:
                kv_pairs = parse_key_value_line(line)
                tabular_cols = parse_tabular_line(line) if not kv_pairs else []
                
                if not kv_pairs and not tabular_cols and stripped:
                    # 可能是表格标题或说明
                    if not table_title and len(stripped) < 100:
                        table_title = stripped
                    elif table_title:
                        table_description.append(stripped)
            
            # 解析优先级：先尝试键值对，再尝试表格
            kv_pairs = parse_key_value_line(line)
            
            # 只有明确不是键值对的行，才尝试表格解析
            if not kv_pairs:
                tabular_cols = parse_tabular_line(line)
            else:
                tabular_cols = []
            
            if tabular_cols:
                result["metadata"]["parsed_lines"] += 1
                
                # 如果还没有表头，第一行作为表头
                if table_headers is None:
                    # 检查是否看起来像表头（通常表头包含字母，且长度适中）
                    has_letters = any(any(c.isalpha() for c in col) for col in tabular_cols)
                    avg_length = sum(len(col) for col in tabular_cols) / len(tabular_cols) if tabular_cols else 0
                    
                    # 如果包含字母或平均长度>=1，认为是表头
                    is_header = has_letters or avg_length >= 1
                    
                    if is_header:
                        table_headers = tabular_cols
                    else:
                        # 如果第一行看起来像数据，生成通用列名
                        table_headers = [f"column_{i+1}" if col else f"column_{i+1}" for i, col in enumerate(tabular_cols)]
                    
                    current_table = {
                        "title": table_title,
                        "description": table_description if table_description else None,
                        "header": table_headers,
                        "rows": [],
                    }
                    table_title = None
                    table_description = []
                    
                    # 如果第一行是数据行，也要添加
                    if not is_header:
                        row = {}
                        for i in range(len(table_headers)):
                            if i < len(tabular_cols):
                                row[table_headers[i]] = tabular_cols[i] if tabular_cols[i] else None
                            else:
                                row[table_headers[i]] = None
                        current_table["rows"].append(row)
                else:
                    # 数据行：必须结构化存储为键值对格式
                    row = {}
                    # 处理所有列，包括空列
                    max_cols = max(len(tabular_cols), len(table_headers))
                    for i in range(max_cols):
                        if i < len(table_headers):
                            header = table_headers[i]
                            if i < len(tabular_cols):
                                row[header] = tabular_cols[i] if tabular_cols[i] else None
                            else:
                                row[header] = None
                        else:
                            # 额外的列，使用 column_N 命名
                            row[f"column_{i+1}"] = tabular_cols[i] if tabular_cols[i] else None
                    current_table["rows"].append(row)
                
                continue
            
            # 处理键值对（如果在上面没有解析过）
            if kv_pairs:
                result["metadata"]["parsed_lines"] += 1
                result["metadata"]["key_value_pairs"] += len(kv_pairs)
                # 将多个键值对合并到一个对象中，直接添加到 data
                result["data"].append(kv_pairs)
                
    except FileNotFoundError:
        logging.error(f"文件未找到: {input_path}")
        raise
    except Exception as e:
        logging.error(f"读取文件时出错: {e}")
        raise
    
    # 保存最后一个节段
    if current_section:
        result["sections"].append(current_section)
        result["metadata"]["sections_count"] += 1
    
    # 保存最后一个表格（如果有）
    if current_table and current_table.get("rows"):
        result["tables"].append(current_table)
        result["metadata"]["tables_count"] += 1
    
    # 提取结尾文本（最后几行非空、非分隔符的文本）
    if lines_buffer:
        footer_lines = []
        for line in reversed(lines_buffer):
            stripped = line.strip()
            if not stripped:
                continue
            separator_chars = set("+-=")
            if len(stripped) >= 10 and all(c in separator_chars for c in stripped[:10]):
                break
            footer_lines.insert(0, stripped)
        
        # 只保留最后几行作为结尾文本（避免包含太多内容）
        if footer_lines:
            # 检查最后几行是否看起来像结尾文本（不是键值对、不是表格）
            last_lines = footer_lines[-3:] if len(footer_lines) > 3 else footer_lines
            footer_text = " ".join(last_lines)
            # 如果结尾文本很短且不包含键值对特征，认为是结尾文本
            if len(footer_text) < 200 and ":" not in footer_text:
                result["footer"] = footer_text
    
    # 写入 JSON 文件
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        logging.info(f"成功转换 {result['metadata']['parsed_lines']} 行数据到 {output_path}")
    except Exception as e:
        logging.error(f"写入 JSON 文件时出错: {e}")
        raise


def main():
    """主函数"""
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
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        convert_to_json(args.input, args.output)
        print(f"转换完成: {args.input} -> {args.output}")
    except Exception as e:
        logging.error(f"转换失败: {e}")
        sys.exit(1)


if __name__ == "__main__":
    setup_logging()
    main()
'''
    return code


def _generate_tabular_parser(analysis: Dict[str, Any], pattern_info: Dict[str, Any]) -> str:
    """生成表格解析器代码"""
    tabular_info = pattern_info.get("tabular_info", {})
    delimiter = tabular_info.get("delimiter", "\\t")
    headers = tabular_info.get("header", [])
    
    headers_str = json.dumps(headers, ensure_ascii=False) if headers else "[]"
    
    code = f'''"""
日志文件转 JSON 转换器
自动生成：基于表格模式检测
"""
import argparse
import json
import logging
import sys
from typing import Dict, Any, List


def setup_logging():
    """配置日志"""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON
    
    Args:
        input_path: 输入文件路径
        output_path: 输出 JSON 文件路径
    """
    result = {{
        "metadata": {{
            "source_file": input_path,
            "total_lines": 0,
            "parsed_rows": 0,
        }},
        "headers": {headers_str},
        "data": [],
    }}
    
    delimiter = "{delimiter}"
    expected_headers = {headers_str}
    
    try:
        with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
            header_found = False
            
            for line_num, line in enumerate(f, 1):
                result["metadata"]["total_lines"] += 1
                stripped = line.strip()
                
                if not stripped or stripped.startswith(("+", "-", "=", "#")):
                    continue
                
                columns = [col.strip() for col in stripped.split(delimiter) if col.strip()]
                
                if not header_found and len(columns) >= 2:
                    # 尝试识别表头
                    if not expected_headers or all(col.lower() in [h.lower() for h in expected_headers] for col in columns[:len(expected_headers)]):
                        result["headers"] = columns
                        header_found = True
                        continue
                
                if header_found and len(columns) == len(result["headers"]):
                    row = {{result["headers"][i]: col for i, col in enumerate(columns)}}
                    result["data"].append(row)
                    result["metadata"]["parsed_rows"] += 1
                elif header_found:
                    logging.warning(f"第 {{line_num}} 行列数不匹配: 期望 {{len(result['headers'])}}, 实际 {{len(columns)}}")
                    
    except FileNotFoundError:
        logging.error(f"文件未找到: {{input_path}}")
        raise
    except Exception as e:
        logging.error(f"读取文件时出错: {{e}}")
        raise
    
    # 写入 JSON 文件
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        logging.info(f"成功转换 {{result['metadata']['parsed_rows']}} 行数据到 {{output_path}}")
    except Exception as e:
        logging.error(f"写入 JSON 文件时出错: {{e}}")
        raise


def main():
    """主函数"""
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
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        convert_to_json(args.input, args.output)
        print(f"转换完成: {{args.input}} -> {{args.output}}")
    except Exception as e:
        logging.error(f"转换失败: {{e}}")
        sys.exit(1)


if __name__ == "__main__":
    setup_logging()
    main()
'''
    return code


def _generate_hierarchical_parser(analysis: Dict[str, Any], pattern_info: Dict[str, Any]) -> str:
    """生成层次结构解析器代码"""
    code = '''"""
日志文件转 JSON 转换器
自动生成：基于层次结构模式检测
"""
import argparse
import json
import logging
import sys
from typing import Dict, Any, List, Optional


def setup_logging():
    """配置日志"""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def parse_hierarchical_structure(lines: List[str]) -> List[Dict[str, Any]]:
    """
    解析层次结构
    
    Args:
        lines: 输入行列表
        
    Returns:
        层次化的数据结构
    """
    structure = []
    stack = []
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=")):
            continue
        
        indent = len(line) - len(line.lstrip())
        level = indent // 2  # 假设每2个空格为一个层级
        
        # 清理栈，移除更深层级
        while stack and stack[-1]["level"] >= level:
            stack.pop()
        
        item = {
            "level": level,
            "content": stripped,
            "line": i + 1,
        }
        
        if stack:
            item["parent"] = stack[-1]["content"][:50]
        
        structure.append(item)
        stack.append(item)
    
    return structure


def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON
    
    Args:
        input_path: 输入文件路径
        output_path: 输出 JSON 文件路径
    """
    result = {
        "metadata": {
            "source_file": input_path,
            "total_lines": 0,
        },
        "structure": [],
    }
    
    try:
        with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
            result["metadata"]["total_lines"] = len(lines)
            
        result["structure"] = parse_hierarchical_structure(lines)
                    
    except FileNotFoundError:
        logging.error(f"文件未找到: {input_path}")
        raise
    except Exception as e:
        logging.error(f"读取文件时出错: {e}")
        raise
    
    # 写入 JSON 文件
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        logging.info(f"成功解析 {len(result['structure'])} 个层次结构项到 {output_path}")
    except Exception as e:
        logging.error(f"写入 JSON 文件时出错: {e}")
        raise


def main():
    """主函数"""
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
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        convert_to_json(args.input, args.output)
        print(f"转换完成: {args.input} -> {args.output}")
    except Exception as e:
        logging.error(f"转换失败: {e}")
        sys.exit(1)


if __name__ == "__main__":
    setup_logging()
    main()
'''
    return code


def _generate_mixed_parser(analysis: Dict[str, Any], pattern_info: Dict[str, Any]) -> str:
    """生成混合模式解析器代码"""
    return _generate_generic_parser(analysis, pattern_info)


def _generate_generic_parser(analysis: Dict[str, Any], pattern_info: Dict[str, Any]) -> str:
    """生成通用解析器代码"""
    code = '''"""
日志文件转 JSON 转换器
自动生成：通用解析器
"""
import argparse
import json
import logging
import re
import sys
from typing import Dict, Any, List


def setup_logging():
    """配置日志"""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def parse_line(line: str) -> Dict[str, Any]:
    """
    解析单行数据
    
    Args:
        line: 输入行
        
    Returns:
        解析后的数据字典
    """
    line = line.strip()
    if not line or line.startswith(("+", "-", "=", "#")):
        return {}
    
    result = {
        "raw": line,
    }
    
    # 尝试键值对模式
    kv_pattern = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*[:=]\s*(.+)$")
    kv_match = kv_pattern.match(line)
    if kv_match:
        result["type"] = "key_value"
        result["key"] = kv_match.group(1)
        result["value"] = kv_match.group(2).strip()
        return result
    
    # 尝试表格模式（多个分隔符）
    delimiters = ["\\t", "|", ",", ";"]
    for delim in delimiters:
        if delim in line:
            cols = [col.strip() for col in line.split(delim) if col.strip()]
            if len(cols) >= 2:
                result["type"] = "tabular"
                result["columns"] = cols
                return result
    
    # 默认作为文本
    result["type"] = "text"
    return result


def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON
    
    Args:
        input_path: 输入文件路径
        output_path: 输出 JSON 文件路径
    """
    result = {
        "metadata": {
            "source_file": input_path,
            "total_lines": 0,
            "parsed_lines": 0,
        },
        "data": [],
    }
    
    try:
        with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
            for line_num, line in enumerate(f, 1):
                result["metadata"]["total_lines"] += 1
                
                parsed = parse_line(line)
                if parsed:
                    parsed["line_number"] = line_num
                    result["data"].append(parsed)
                    result["metadata"]["parsed_lines"] += 1
                    
    except FileNotFoundError:
        logging.error(f"文件未找到: {input_path}")
        raise
    except Exception as e:
        logging.error(f"读取文件时出错: {e}")
        raise
    
    # 写入 JSON 文件
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        logging.info(f"成功转换 {result['metadata']['parsed_lines']} 行数据到 {output_path}")
    except Exception as e:
        logging.error(f"写入 JSON 文件时出错: {e}")
        raise


def main():
    """主函数"""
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
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        convert_to_json(args.input, args.output)
        print(f"转换完成: {args.input} -> {args.output}")
    except Exception as e:
        logging.error(f"转换失败: {e}")
        sys.exit(1)


if __name__ == "__main__":
    setup_logging()
    main()
'''
    return code

