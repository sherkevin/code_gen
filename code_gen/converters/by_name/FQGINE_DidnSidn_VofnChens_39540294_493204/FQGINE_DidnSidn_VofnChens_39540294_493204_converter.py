"""
日志文件转 JSON 转换器（优化版）
自动生成：基于键值对模式检测
"""

import argparse
import json
import logging
import re
from typing import Dict, Any, List


def setup_logging():
    """配置日志"""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def parse_key_value_line(line: str) -> Dict[str, Any]:
    """
    解析键值对行，支持多种分隔符（:、=、->等）。
    支持嵌套对象和数组，智能识别数据类型。
    
    Args:
        line: 输入行
        
    Returns:
        键值对字典
    """
    line = line.strip()
    if not line or line.startswith(("+", "-", "=", "#")):
        return {}

    result = {}
    # 支持的分隔符模式
    separator_pattern = r"[:=]|->"
    key_value_pattern = re.compile(rf"^([A-Za-z_][A-Za-z0-9_\s]*?)\s*({separator_pattern})\s*(.*)$")

    match = key_value_pattern.match(line)
    if match:
        key = match.group(1).strip()
        separator = match.group(2)
        raw_value = match.group(3).strip()

        # 智能识别数据类型
        value = convert_value_type(raw_value)
        result[key] = value

    return result


def convert_value_type(value: str) -> Any:
    """
    智能识别并转换值的数据类型。
    
    Args:
        value: 原始字符串值
        
    Returns:
        转换后的值（字符串、数字、布尔值、列表或嵌套对象）
    """
    # 尝试解析为布尔值
    if value.lower() in ("true", "false"):
        return value.lower() == "true"

    # 尝试解析为数字
    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            pass

    # 尝试解析为列表
    if value.startswith("[") and value.endswith("]"):
        items = [item.strip() for item in value[1:-1].split(",")]
        return [convert_value_type(item) for item in items]

    # 尝试解析为嵌套对象
    if value.startswith("{") and value.endswith("}"):
        nested_kv = {}
        inner_items = [item.strip() for item in value[1:-1].split(",")]
        for item in inner_items:
            kv_match = re.match(r"([A-Za-z_][A-Za-z0-9_\s]*?)\s*[:=]\s*(.*)$", item)
            if kv_match:
                nested_key = kv_match.group(1).strip()
                nested_value = convert_value_type(kv_match.group(2).strip())
                nested_kv[nested_key] = nested_value
        return nested_kv

    # 默认返回字符串
    return value


def handle_indentation(lines: List[str]) -> Dict[str, Any]:
    """
    处理缩进表示的层次结构，生成嵌套字典。
    
    Args:
        lines: 文件的所有行
        
    Returns:
        包含层次结构的嵌套字典
    """
    result = {}
    stack = [(0, result)]  # (缩进级别, 当前层级字典)

    for line in lines:
        stripped = line.lstrip()
        indent_level = len(line) - len(stripped)
        current_dict = {}

        # 解析当前行的键值对
        kv_pairs = parse_key_value_line(stripped)
        if kv_pairs:
            current_dict.update(kv_pairs)

        # 根据缩进级别更新嵌套结构
        while stack and indent_level <= stack[-1][0]:
            stack.pop()

        if stack:
            parent_level, parent_dict = stack[-1]
            parent_dict.update(current_dict)
        else:
            result.update(current_dict)

        # 将当前层级压入栈
        stack.append((indent_level, current_dict))

    return result


def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON，输出 KeyValues 类型的数据块。
    
    Args:
        input_path: 输入文件路径
        output_path: 输出 JSON 文件路径
    """
    result = {
        "fileName": input_path.split("/")[-1],
        "header": {},
        "sections": [],
    }

    try:
        with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
            all_lines = f.readlines()

        # 处理缩进和层次结构
        structured_data = handle_indentation(all_lines)

        # 构建 KeyValues 数据块
        key_values_block = {
            "blockType": "KeyValues",
            "title": "键值对标题",
            "data": structured_data,
        }

        # 添加到结果中
        result["sections"].append({
            "sectionTitle": "主区块",
            "blocks": [key_values_block],
        })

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
        logging.info(f"成功转换数据到 {output_path}")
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