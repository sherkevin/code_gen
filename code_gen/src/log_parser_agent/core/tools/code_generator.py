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


# SECTION: KV_START
def parse_key_value_line(line: str) -> Dict[str, str]:
    """
    解析键值对行（支持一行中包含多个键值对）
    保留完整的键名，包括空格（如 "BZ Etrk Hsrpgdbx Wxgbmucway Bjsosyhcanr"）
    
    Args:
        line: 输入行
        
    Returns:
        键值对字典
    """
    line = line.strip()
    if not line or line.startswith(("+", "-", "=", "#")):
        return {}
    
    result = {}
    
    # 改进的方法：支持包含空格的完整键名
    # 模式1: 键名可能包含空格，以 : 或 = 结尾，后面跟值
    # 例如: "BZ Etrk Hsrpgdbx Wxgbmucway Bjsosyhcanr : L"
    # 模式2: 键名是单个单词，以 : 或 = 结尾
    # 例如: "Szp VC PF Bingevej : U"
    
    # 先尝试匹配包含空格的完整键名（更通用）
    # 键名：字母开头的单词序列（可能包含空格），后跟 : 或 =
    full_key_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    full_key_matches = list(full_key_pattern.finditer(line))
    
    if full_key_matches:
        # 提取每个键值对，保留完整的键名
        for i, match in enumerate(full_key_matches):
            key = match.group(1).strip()  # 保留完整键名，但去除首尾空格
            value_start = match.end()  # 值的开始位置（在 : 或 = 之后）
            
            # 找到下一个键的开始位置，或行尾
            if i + 1 < len(full_key_matches):
                value_end = full_key_matches[i + 1].start()
            else:
                value_end = len(line)
            
            # 提取值并清理
            value = line[value_start:value_end].strip()
            # 清理值：去除两端的 | 符号和多余空格
            value = value.strip("|").strip()
            
            # 只添加非空值
            if key and value:
                result[key] = value
    
    return result
# SECTION: KV_END


# SECTION: TABLE_START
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
        
        # 移除首尾的 |
        content = line[1:-1]
        
        # 按 | 分割，保留所有列（包括空列）
        if "|" in content:
            # 如果有 | 分隔符，直接分割，保留空字符串
            columns = [col.strip() for col in content.split("|")]
        else:
            # 如果没有 |，可能是固定宽度列（用多个空格分隔）
            # 使用正则表达式分割多个空格（至少2个空格）
            columns = [col.strip() for col in re.split(r"\s{2,}", content)]
        
        # 返回所有列，包括空列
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
# SECTION: TABLE_END


# SECTION: METADATA_START
def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON
    保留所有语义信息：节段、表格标题、完整键名、结尾文本等
    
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
        "footer_text": [],  # 结尾文本
    }
    
    current_section = None
    current_table = None
    table_headers = None
    table_title = None  # 表格标题
    table_description = []  # 表格说明文字
    in_table = False
    lines_before_table = []  # 表格前的文字（可能是标题或说明）
    
    try:
        with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
            all_lines = f.readlines()
            result["metadata"]["total_lines"] = len(all_lines)
            
            for line_num, line in enumerate(all_lines, 1):
                stripped = line.strip()
                original_line = line.rstrip("\n\r")
                
                # 检测节段分隔符（如 "-------------------- Izkp Ahtpm Tlbnshvmni --------------------"）
                if len(stripped) > 10:
                    separator_chars = sum(1 for c in stripped if c in "-=+")
                    if separator_chars >= len(stripped) * 0.5:  # 至少50%是分隔符字符
                        # 尝试提取节段标题
                        title_match = re.search(r"[-=+]{3,}\s*([^-=+]+?)\s*[-=+]{3,}", stripped)
                        if title_match:
                            section_title = title_match.group(1).strip()
                            # 保存当前节段（如果有）
                            if current_section:
                                result["sections"].append(current_section)
                                result["metadata"]["sections_count"] += 1
                            # 创建新节段
                            current_section = {
                                "title": section_title,
                                "separator": stripped,
                                "line_number": line_num,
                                "data": [],
                                "tables": [],
                            }
                            # 保存当前表格到节段（如果有）
                            if current_table and current_table.get("rows"):
                                if table_title:
                                    current_table["title"] = table_title
                                if table_description:
                                    current_table["description"] = " ".join(table_description)
                                current_section["tables"].append(current_table)
                                result["tables"].append(current_table)
                                result["metadata"]["tables_count"] += 1
                                current_table = None
                                table_headers = None
                                table_title = None
                                table_description = []
                                in_table = False
                                lines_before_table = []
                            continue
                
                # 如果当前有节段，继续处理
                if current_section is None and not stripped.startswith(("+", "-", "=")):
                    # 文件开头的非节段内容
                    pass
                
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
                        # 检查表格前的文字，可能是标题或说明
                        if lines_before_table:
                            # 最后一行可能是标题，前面的可能是说明
                            if len(lines_before_table) == 1:
                                table_title = lines_before_table[0]
                            else:
                                table_title = lines_before_table[-1] if lines_before_table else None
                                table_description = lines_before_table[:-1] if len(lines_before_table) > 1 else []
                            lines_before_table = []
                        
                        # 检查是否看起来像表头
                        has_letters = any(any(c.isalpha() for c in col) for col in tabular_cols if col)
                        avg_length = sum(len(col) for col in tabular_cols if col) / len([c for c in tabular_cols if c]) if tabular_cols else 0
                        
                        is_header = has_letters or avg_length >= 1
                        
                        if is_header:
                            # 保留所有列，包括空列
                            table_headers = tabular_cols
                            current_table = {
                                "header": table_headers,
                                "rows": [],
                            }
                            if table_title:
                                current_table["title"] = table_title
                            if table_description:
                                current_table["description"] = " ".join(table_description)
                            in_table = True
                        else:
                            # 如果第一行看起来像数据，生成通用列名（包括空列）
                            table_headers = [f"column_{i+1}" if not col or col.strip() == "" else col.strip() for i, col in enumerate(tabular_cols)]
                            current_table = {
                                "header": table_headers,
                                "rows": [],
                            }
                            if table_title:
                                current_table["title"] = table_title
                            if table_description:
                                current_table["description"] = " ".join(table_description)
                            # 第一行也是数据行
                            row = {}
                            for i, col in enumerate(tabular_cols):
                                header = table_headers[i] if i < len(table_headers) else f"column_{i+1}"
                                row[header] = col.strip() if col else ""
                            current_table["rows"].append(row)
                            in_table = True
                    else:
                        # 数据行：保留所有列，包括空列
                        row = {}
                        for i, col in enumerate(tabular_cols):
                            if i < len(table_headers):
                                header = table_headers[i]
                            else:
                                header = f"column_{i+1}"
                            row[header] = col.strip() if col else ""
                        # 如果列数少于表头，补充空值
                        for i in range(len(tabular_cols), len(table_headers)):
                            row[table_headers[i]] = ""
                        current_table["rows"].append(row)
                    
                    continue
                
                # 如果不在表格中，收集可能的表格标题/说明
                if not in_table and not kv_pairs and stripped and not stripped.startswith(("+", "-", "=")):
                    lines_before_table.append(stripped)
                
                # 处理键值对
                if kv_pairs:
                    result["metadata"]["parsed_lines"] += 1
                    result["metadata"]["key_value_pairs"] += len(kv_pairs)
                    kv_data = dict(kv_pairs)
                    kv_data["line_number"] = line_num
                    result["data"].append(kv_data)
                    if current_section:
                        current_section["data"].append(kv_data)
                
                # 处理其他文本行（非键值对、非表格、非分隔符）
                # 这些行可能是表格标题、说明或其他文本
                if not kv_pairs and not tabular_cols and stripped and not stripped.startswith(("+", "-", "=")):
                    # 如果不在表格中，且不是键值对，可能是其他文本
                    # 暂时不处理，让后续逻辑处理
                    pass
                
                # 检测表格结束（遇到分隔符或空行后）
                if in_table and not tabular_cols and stripped.startswith(("+", "-", "=")):
                    in_table = False
                
        # 保存最后一个节段
        if current_section:
            result["sections"].append(current_section)
            result["metadata"]["sections_count"] += 1
        
        # 保存最后一个表格
        if current_table and current_table.get("rows"):
            if table_title:
                current_table["title"] = table_title
            if table_description:
                current_table["description"] = " ".join(table_description)
            result["tables"].append(current_table)
            result["metadata"]["tables_count"] += 1
            if current_section:
                current_section["tables"].append(current_table)
        
        # 收集结尾文本（在最后一个表格或节段之后的文本）
        # 重新读取文件，找到最后一个表格/节段之后的行
        if all_lines:
            # 找到最后一个表格或节段的结束位置
            last_data_line = 0
            for i, line in enumerate(all_lines, 1):
                stripped = line.strip()
                if stripped and not stripped.startswith(("+", "-", "=")):
                    # 检查是否是键值对或表格
                    test_kv = parse_key_value_line(line)
                    test_tab = parse_tabular_line(line)
                    if test_kv or test_tab:
                        last_data_line = i
            
            # 收集最后数据行之后的所有非空文本行作为结尾文本
            for i in range(last_data_line, len(all_lines)):
                line = all_lines[i]
                stripped = line.strip()
                if stripped and not stripped.startswith(("+", "-", "=")):
                    test_kv = parse_key_value_line(line)
                    test_tab = parse_tabular_line(line)
                    if not test_kv and not test_tab:
                        result["footer_text"].append({
                            "line_number": i + 1,
                            "text": stripped,
                        })
                
    except FileNotFoundError:
        logging.error(f"文件未找到: {input_path}")
        raise
    except Exception as e:
        logging.error(f"读取文件时出错: {e}")
        raise
    
    # 同时输出到stdout（用于验证）和文件
    try:
        # 输出到stdout用于验证
        print(json.dumps(result, ensure_ascii=False, indent=2))

        # 写入 JSON 文件
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        logging.info(f"成功转换 {result['metadata']['parsed_lines']} 行数据到 {output_path}")
    except Exception as e:
        logging.error(f"写入 JSON 文件时出错: {e}")
        raise
# SECTION: METADATA_END


# SECTION: MAIN_START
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
# SECTION: MAIN_END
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


# SECTION: TABLE_START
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
    
    # 同时输出到stdout（用于验证）和文件
    try:
        # 输出到stdout用于验证
        print(json.dumps(result, ensure_ascii=False, indent=2))

        # 写入 JSON 文件
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        logging.info(f"成功转换 {{result['metadata']['parsed_rows']}} 行数据到 {{output_path}}")
    except Exception as e:
        logging.error(f"写入 JSON 文件时出错: {{e}}")
        raise
# SECTION: TABLE_END


# SECTION: MAIN_START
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
# SECTION: MAIN_END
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


# SECTION: DESCRIPTION_START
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
# SECTION: DESCRIPTION_END


# SECTION: METADATA_START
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
    
    # 同时输出到stdout（用于验证）和文件
    try:
        # 输出到stdout用于验证
        print(json.dumps(result, ensure_ascii=False, indent=2))

        # 写入 JSON 文件
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        logging.info(f"成功解析 {len(result['structure'])} 个层次结构项到 {output_path}")
    except Exception as e:
        logging.error(f"写入 JSON 文件时出错: {e}")
        raise
# SECTION: METADATA_END


# SECTION: MAIN_START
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
# SECTION: MAIN_END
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


# SECTION: DESCRIPTION_START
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
# SECTION: DESCRIPTION_END


# SECTION: METADATA_START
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
    
    # 同时输出到stdout（用于验证）和文件
    try:
        # 输出到stdout用于验证
        print(json.dumps(result, ensure_ascii=False, indent=2))

        # 写入 JSON 文件
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        logging.info(f"成功转换 {result['metadata']['parsed_lines']} 行数据到 {output_path}")
    except Exception as e:
        logging.error(f"写入 JSON 文件时出错: {e}")
        raise
# SECTION: METADATA_END


# SECTION: MAIN_START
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
# SECTION: MAIN_END
'''
    return code

