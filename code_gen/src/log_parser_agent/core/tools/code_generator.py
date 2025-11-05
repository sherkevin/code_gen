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
    
    Args:
        line: 输入行
        
    Returns:
        键值对字典
    """
    line = line.strip()
    if not line or line.startswith(("+", "-", "=", "#")):
        return {}
    
    result = {}
    
    # 改进的方法：找到所有键的位置，然后提取每个键值对
    # 键名必须是字母开头，不包含空格
    key_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)\s*[:=]\s*")
    key_matches = list(key_pattern.finditer(line))
    
    if not key_matches:
        # 如果没有找到键值对模式，返回空
        return {}
    
    # 提取每个键值对
    for i, match in enumerate(key_matches):
        key = match.group(1)  # 键名不包含空格，不需要strip
        value_start = match.end()  # 值的开始位置（在 : 或 = 之后）
        
        # 找到下一个键的开始位置，或行尾
        if i + 1 < len(key_matches):
            value_end = key_matches[i + 1].start()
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


def parse_tabular_line(line: str) -> List[str]:
    """
    解析表格行（用 | 分隔的列）
    
    Args:
        line: 输入行
        
    Returns:
        列列表，如果不是表格格式则返回空列表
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
        content = line[1:-1].strip()
        if not content:
            return []
        
        # 按 | 分割，但需要处理固定宽度列（多个空格）
        if "|" in content:
            # 如果有 | 分隔符，直接分割
            columns = [col.strip() for col in content.split("|") if col.strip()]
        else:
            # 如果没有 |，可能是固定宽度列（用多个空格分隔）
            # 使用正则表达式分割多个空格（至少2个空格）
            columns = [col.strip() for col in re.split(r"\s{2,}", content) if col.strip()]
        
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
        parts = [col.strip() for col in line.split("|") if col.strip()]
        if len(parts) >= 2:
            return parts
    
    return []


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
            "key_value_pairs": 0,
            "tables_count": 0,
        },
        "data": [],  # 键值对数据
        "tables": [],  # 表格数据（结构化）
    }
    
    current_table = None
    table_headers = None
    
    try:
        with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
            for line_num, line in enumerate(f, 1):
                result["metadata"]["total_lines"] += 1
                
                # 检测节段分隔符
                stripped = line.strip()
                if len(stripped) > 0 and all(c in "+-=" for c in stripped[:10]):
                    # 分隔符行：保存当前表格（如果有）
                    if current_table and current_table.get("rows"):
                        result["tables"].append(current_table)
                        result["metadata"]["tables_count"] += 1
                        current_table = None
                        table_headers = None
                    continue
                
                # 解析优先级：先尝试键值对，再尝试表格
                # 这样可以避免包含键值对特征的行被误识别为表格
                kv_pairs = parse_key_value_line(line)
                
                # 只有明确不是键值对的行，才尝试表格解析
                if not kv_pairs:
                    # 尝试解析表格格式
                    tabular_cols = parse_tabular_line(line)
                else:
                    tabular_cols = []
                
                if tabular_cols:
                    result["metadata"]["parsed_lines"] += 1
                    
                    # 如果还没有表头，第一行作为表头
                    # 对于表格格式，第一行通常是表头，除非明显是数据
                    if table_headers is None:
                        # 第一行表格数据作为表头
                        # 检查是否看起来像表头（通常表头包含字母，且长度适中）
                        has_letters = any(any(c.isalpha() for c in col) for col in tabular_cols)
                        avg_length = sum(len(col) for col in tabular_cols) / len(tabular_cols) if tabular_cols else 0
                        
                        # 如果包含字母或平均长度>=1，认为是表头
                        is_header = has_letters or avg_length >= 1
                        
                        if is_header:
                            table_headers = tabular_cols
                            current_table = {
                                "header": table_headers,
                                "rows": [],
                            }
                        else:
                            # 如果第一行看起来像数据，生成通用列名
                            table_headers = [f"column_{i+1}" for i in range(len(tabular_cols))]
                            current_table = {
                                "header": table_headers,
                                "rows": [],
                            }
                            # 第一行也是数据行，结构化存储
                            row = {table_headers[i]: tabular_cols[i] for i in range(len(table_headers))}
                            current_table["rows"].append(row)
                    else:
                        # 数据行：必须结构化存储为键值对格式
                        if len(tabular_cols) == len(table_headers):
                            # 列数匹配，创建键值对对象（这是标准格式）
                            row = {table_headers[i]: tabular_cols[i] for i in range(len(table_headers))}
                            current_table["rows"].append(row)
                        else:
                            # 列数不匹配：尝试部分匹配或保存原始数据
                            # 尽量结构化，只匹配能匹配的列
                            row = {}
                            for i in range(min(len(tabular_cols), len(table_headers))):
                                row[table_headers[i]] = tabular_cols[i]
                            # 如果有额外的列，用 column_N 命名
                            if len(tabular_cols) > len(table_headers):
                                for i in range(len(table_headers), len(tabular_cols)):
                                    row[f"column_{i+1}"] = tabular_cols[i]
                            # 如果有缺失的列，标记为 None
                            if len(tabular_cols) < len(table_headers):
                                for i in range(len(tabular_cols), len(table_headers)):
                                    row[table_headers[i]] = None
                            current_table["rows"].append(row)
                    
                    # 不在 sections 中重复存储表格（已经在顶层 tables 中）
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
    
    # 保存最后一个表格（如果有）
    if current_table and current_table.get("rows"):
        result["tables"].append(current_table)
        result["metadata"]["tables_count"] += 1
    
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

