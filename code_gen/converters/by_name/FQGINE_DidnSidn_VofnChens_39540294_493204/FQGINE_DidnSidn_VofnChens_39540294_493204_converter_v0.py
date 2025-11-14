"""
日志文件转 JSON 转换器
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
    解析单行键值对，支持多种分隔符（:、=、->等）。
    智能识别数据类型（字符串、数字、布尔值等）。
    
    Args:
        line: 输入行
        
    Returns:
        键值对字典
    """
    line = line.strip()
    if not line or line.startswith(("+", "-", "=", "#")):
        return {}

    # 支持的分隔符模式
    separators = r"[:=]|->"
    pattern = re.compile(rf"^([A-Za-z_][A-Za-z0-9_\s]*)\s*({separators})\s*(.*)$")
    match = pattern.match(line)

    if not match:
        return {}

    key = match.group(1).strip()
    value = match.group(3).strip()

    # 智能识别数据类型
    if value.isdigit():
        value = int(value)
    elif re.match(r"^\d+\.\d+$", value):
        value = float(value)
    elif value.lower() in ("true", "false"):
        value = value.lower() == "true"
    elif value.startswith("[") and value.endswith("]"):
        # 列表解析
        value = [item.strip() for item in value[1:-1].split(",") if item.strip()]
    elif value.startswith("{") and value.endswith("}"):
        # 嵌套对象解析（递归）
        nested_lines = [f"{k}: {v}" for k, v in json.loads(value).items()]
        value = parse_nested_key_values(nested_lines)

    return {key: value}


def parse_nested_key_values(lines: List[str]) -> Dict[str, Any]:
    """
    解析嵌套的键值对（递归处理）。
    
    Args:
        lines: 包含嵌套键值对的行列表
        
    Returns:
        嵌套键值对字典
    """
    result = {}
    for line in lines:
        kv_pair = parse_key_value_line(line)
        result.update(kv_pair)
    return result


def detect_indentation_level(line: str) -> int:
    """
    检测行的缩进级别。
    
    Args:
        line: 输入行
        
    Returns:
        缩进级别（空格数除以4）
    """
    match = re.match(r"^(\s*)", line)
    if match:
        return len(match.group(1)) // 4
    return 0


def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON 格式。
    输出 KeyValues 类型的数据块。
    
    Args:
        input_path: 输入文件路径
        output_path: 输出 JSON 文件路径
    """
    result = {
        "fileName": input_path.split("/")[-1],
        "header": {},
        "sections": [],
    }

    current_section = None
    current_block = None
    stack = []  # 用于处理嵌套结构

    try:
        with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
            all_lines = f.readlines()

        for line_num, line in enumerate(all_lines, 1):
            stripped = line.strip()
            original_line = line.rstrip("\n")

            # 检测节段分隔符
            if stripped.startswith("=" * 5) or stripped.startswith("-" * 5):
                if current_section:
                    result["sections"].append(current_section)
                current_section = {"sectionTitle": stripped, "blocks": []}
                continue

            # 检测缩进级别
            indent_level = detect_indentation_level(line)

            # 处理嵌套结构
            while len(stack) > indent_level:
                stack.pop()

            # 解析键值对
            kv_pairs = parse_key_value_line(stripped)
            if kv_pairs:
                if not current_block or current_block["blockType"] != "KeyValues":
                    current_block = {"blockType": "KeyValues", "title": "键值对标题", "data": {}}
                    if current_section:
                        current_section["blocks"].append(current_block)
                    else:
                        logging.warning(f"未找到节段，但有键值对数据：{kv_pairs}")
                current_block["data"].update(kv_pairs)

            # 处理其他文本行
            elif stripped and not stripped.startswith(("+", "-", "=")):
                if current_block and current_block["blockType"] == "DescriptiveText":
                    current_block["text"] += "\n" + stripped
                else:
                    current_block = {"blockType": "DescriptiveText", "text": stripped}
                    if current_section:
                        current_section["blocks"].append(current_block)

        # 保存最后一个节段
        if current_section:
            result["sections"].append(current_section)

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