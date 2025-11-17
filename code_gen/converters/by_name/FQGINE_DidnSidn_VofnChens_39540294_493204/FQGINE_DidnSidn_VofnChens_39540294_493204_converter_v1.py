"""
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
def parse_key_value_line(line: str, current_indent: int = 0) -> (Dict[str, Any], int):
    """
    解析键值对行（支持多种分隔符和层次结构）
    
    Args:
        line: 输入行
        current_indent: 当前的缩进层级
        
    Returns:
        键值对字典和当前行的缩进层级
    """
    line = line.rstrip("\n")
    stripped = line.lstrip()
    indent = len(line) - len(stripped)
    if not stripped or stripped.startswith(("+", "-", "=", "#")):
        return {}, indent

    # 支持的分隔符：:、=、->
    separators = [":", "=", "->"]
    separator_found = None
    for sep in separators:
        if sep in stripped:
            separator_found = sep
            break

    if not separator_found:
        return {}, indent

    key, value = stripped.split(separator_found, 1)
    key = key.strip()
    value = value.strip()

    # 智能识别数据类型
    value = convert_value_type(value)

    # 确保键名不为空
    if not key:
        return {}, indent

    return {key: value}, indent


def convert_value_type(value: str) -> Any:
    """
    智能识别并转换数据类型
    
    Args:
        value: 原始字符串值
        
    Returns:
        转换后的值（字符串、数字、布尔值或列表）
    """
    # 尝试转换为数字
    if value.isdigit():
        return int(value)
    try:
        return float(value)
    except ValueError:
        pass

    # 尝试转换为布尔值
    if value.lower() in ["true", "false"]:
        return value.lower() == "true"

    # 尝试转换为列表
    if value.startswith("[") and value.endswith("]"):
        items = [item.strip() for item in value[1:-1].split(",") if item.strip()]
        return [convert_value_type(item) for item in items]

    # 默认返回字符串
    return value


def build_hierarchy(data: List[Dict[str, Any]], indents: List[int]) -> Dict[str, Any]:
    """
    根据缩进构建层次结构
    
    Args:
        data: 键值对列表
        indents: 缩进层级列表
        
    Returns:
        层次化的键值对字典
    """
    stack = []
    result = {}

    for i, (item, indent) in enumerate(zip(data, indents)):
        if not item:  # 跳过空字典项
            continue
        key, value = list(item.items())[0]
        while stack and stack[-1]["indent"] >= indent:
            stack.pop()
        if stack:
            parent = stack[-1]["data"]
            # 确保parent是字典类型
            if not isinstance(parent, dict):
                # 如果parent不是字典，创建一个新的字典并替换
                parent_dict = {}
                stack[-1]["data"] = parent_dict
                parent = parent_dict
            if key not in parent:
                parent[key] = value
            elif isinstance(parent[key], dict) and isinstance(value, dict):
                parent[key].update(value)
            else:
                # 优化重复键处理逻辑，避免潜在冲突
                existing_value = parent[key]
                if not isinstance(existing_value, list):
                    parent[key] = [existing_value]
                parent[key].append(value)
            # 只有当value是字典时，才将其添加到stack中
            if isinstance(value, dict):
                stack.append({"indent": indent, "data": value})
        else:
            # 确保顶层键的唯一性
            if key in result:
                existing_value = result[key]
                if not isinstance(existing_value, list):
                    result[key] = [existing_value]
                result[key].append(value)
            else:
                result[key] = value
            # 只有当value是字典时，才将其添加到stack中
            if isinstance(value, dict):
                stack.append({"indent": indent, "data": value})

    return result
# SECTION: KV_END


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
        "fileName": input_path,
        "header": {},
        "sections": [],
    }

    current_section = None
    current_data = []
    current_indents = []

    try:
        with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
            all_lines = f.readlines()

            for line_num, line in enumerate(all_lines, 1):
                kv_pairs, indent = parse_key_value_line(line)

                if kv_pairs:
                    current_data.append(kv_pairs)
                    current_indents.append(indent)
                else:
                    # 如果遇到空行或其他内容，结束当前块
                    if current_data:
                        hierarchy = build_hierarchy(current_data, current_indents)
                        block = {
                            "blockType": "KeyValues",
                            "title": "键值对区块",
                            "data": hierarchy,
                        }
                        if current_section:
                            current_section["blocks"].append(block)
                        else:
                            result["sections"].append({
                                "sectionTitle": "默认区块",
                                "blocks": [block],
                            })
                        current_data = []
                        current_indents = []

                    # 处理其他内容（如描述性文本）
                    stripped = line.strip()
                    if stripped:
                        block = {
                            "blockType": "DescriptiveText",
                            "text": stripped,
                        }
                        if current_section:
                            current_section["blocks"].append(block)
                        else:
                            result["sections"].append({
                                "sectionTitle": "默认区块",
                                "blocks": [block],
                            })

        # 处理最后未完成的块
        if current_data:
            hierarchy = build_hierarchy(current_data, current_indents)
            block = {
                "blockType": "KeyValues",
                "title": "键值对区块",
                "data": hierarchy,
            }
            if current_section:
                current_section["blocks"].append(block)
            else:
                result["sections"].append({
                    "sectionTitle": "默认区块",
                    "blocks": [block],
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
        logging.info(f"成功转换到 {output_path}")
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