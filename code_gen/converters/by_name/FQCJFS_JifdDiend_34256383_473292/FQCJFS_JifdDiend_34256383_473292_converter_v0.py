#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
日志文件转 JSON 转换器（生产就绪版）

功能特性：
- 命令行参数解析（argparse），可配置编码、错误策略与进度反馈
- 健壮的错误处理与日志记录（logging）
- 支持识别节段分隔符与标题，完整保留节段信息（sections）
- 保留完整键名（含空格），支持一行多键值对
- 表格解析保留所有列（包括空列，第一列可能为空），并在表格对象中包含 title 与 description
- 结尾文本保留在 JSON 的 footer 字段（兼容 footer_text 字段）
- 尽可能减少信息损失，生成结构清晰的 JSON 以利于后续 AI 阅读

注意：
- JSON 输出包含字段：sections、tables（顶层）、data（顶层）、footer（及别名 footer_text）
- 表格对象必须包含 title 与 description 字段（若无则为空字符串）
- 表格列完整保留，包括首尾空列
"""

from __future__ import annotations

import argparse
import io
import json
import logging
import os
import re
import sys
from typing import Dict, Any, List, Optional, Tuple


# -----------------------------
# 日志配置
# -----------------------------
def setup_logging(verbosity: int = 0) -> None:
    """
    配置日志记录。
    Args:
        verbosity: 冗长级别，0=INFO，1=DEBUG
    """
    level = logging.DEBUG if verbosity > 0 else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


# -----------------------------
# 解析工具函数
# -----------------------------
_KEY_CANDIDATE = re.compile(r"[A-Za-z_][A-Za-z0-9_\s\-\/]*")
_KV_KEY_FINDER = re.compile(r"([A-Za-z_][A-Za-z0-9_\s\-\/]*?)\s*[:=]\s*")
_SECTION_TITLE_IN_SEP = re.compile(r"[-=+]{3,}\s*([^-=+]+?)\s*[-=+]{3,}")
_ONLY_SEPARATORS = set("=-+_~*")


def parse_key_value_line(line: str) -> Dict[str, str]:
    """
    尝试从一行中解析出一个或多个键值对。
    - 保留完整键名（含空格），不做简化
    - 支持多组键值对
    - 值允许包含管道符、空格、引号等字符，直到下一组键或行尾

    Args:
        line: 输入原始行（不含换行）

    Returns:
        解析得到的键值对（可能为空）
    """
    text = line.strip()
    if not text:
        return {}

    # 避免明显的分隔线或注释
    if text[0] in {"+", "=", "#"} and sum(c in _ONLY_SEPARATORS for c in text) >= int(0.6 * len(text)):
        return {}

    result: Dict[str, str] = {}

    # 在这行中查找所有键的位置，再用切片提取值
    matches = list(_KV_KEY_FINDER.finditer(text))
    if not matches:
        return {}

    # 如果该行同时像“表格行”，谨慎处理：
    # 例如 "key: value | 8.9 |" 仍属于键值对；只要有匹配到键值对就按键值对处理
    for i, m in enumerate(matches):
        key = m.group(1).strip()
        v_start = m.end()
        v_end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        value = text[v_start:v_end].strip()

        # 去除两端多余的分隔符
        value = value.strip().strip("|").strip()
        if key and value != "":
            result[key] = value

    return result


def looks_like_separator_line(s: str) -> bool:
    """
    判断是否为分隔线（主要由分隔符字符构成）。
    """
    s = s.strip()
    if len(s) < 5:
        return False
    sep_count = sum(1 for c in s if c in _ONLY_SEPARATORS)
    return sep_count >= int(0.6 * len(s))


def extract_section_title_from_separator(s: str) -> Optional[str]:
    """
    从分隔线中尝试提取节段标题。
    """
    m = _SECTION_TITLE_IN_SEP.search(s.strip())
    if m:
        title = m.group(1).strip()
        # 允许空标题（尽量保留语义），但仍返回字符串
        return title
    return None


def is_potential_kv_prefix(fragment: str) -> bool:
    """
    判断片段是否像键值对的“键”部分。
    """
    frag = fragment.strip()
    if not frag:
        return False
    # 含有字母或下划线开头的词，且不太长
    return bool(_KEY_CANDIDATE.match(frag))


def parse_tabular_line(line: str) -> List[str]:
    """
    解析表格行（用 | 分隔的列），保留所有列包括空列。

    解析策略：
    - 行中若存在至少两个 '|' 则可能为表格
    - 若在第一个 '|' 之前存在看似键值对的“键: 值”模式，则这行更可能是键值对，不视为表格
    - 按 '|' 拆分，保留首尾空列（即 leading/trailing empty cells）
    - 对仅由分隔符构成的行（例如 '-----+-----'）返回空，避免误解析为数据行

    Args:
        line: 输入原始行（不含换行）

    Returns:
        列列表（包括空列）；若不认为是表格则返回空列表
    """
    raw = line.rstrip("\r\n")
    s = raw.strip()
    if not s:
        return []

    # 排除纯分隔线
    if looks_like_separator_line(s):
        return []

    if "|" not in raw or raw.count("|") < 2:
        return []

    first_pipe = raw.find("|")
    if first_pipe > 0 and ":" in raw[:first_pipe]:
        before_colon = raw[: raw.find(":")]
        if is_potential_kv_prefix(before_colon):
            return []

    # 分割并保留首尾空列
    parts = raw.split("|")
    # 去掉两侧不可见空白，但不丢失空列
    cols = [p.strip() for p in parts]

    # 至少应有3个分段（表示至少两根竖线之间有内容，即 N 列对应 N-1 竖线）
    if len(cols) < 3:
        return []

    return cols


# -----------------------------
# 转换主逻辑
# -----------------------------
def _finalize_current_table(
    current_table: Optional[Dict[str, Any]],
    table_title: Optional[str],
    table_description: List[str],
) -> Optional[Dict[str, Any]]:
    """
    结束当前表格对象，补充 title/description 字段。
    """
    if not current_table:
        return None
    if current_table.get("rows"):
        current_table["title"] = table_title or ""
        current_table["description"] = " ".join(table_description).strip() if table_description else ""
        return current_table
    return None


def convert_to_json(
    input_path: str,
    output_path: str,
    *,
    encoding: str = "utf-8",
    errors: str = "ignore",
    progress_interval: int = 0,
) -> Dict[str, Any]:
    """
    将日志文件转换为 JSON，保留节段、键值对、表格（含标题与说明）、结尾文本等语义信息。

    Args:
        input_path: 输入日志文件路径
        output_path: 输出 JSON 文件路径
        encoding: 文件编码
        errors: 编码错误处理策略（'strict'/'ignore'/'replace'）
        progress_interval: 进度日志输出间隔（按行计数，0 表示不输出进度）

    Returns:
        转换得到的 JSON 对象（同时会写入到 output_path）
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"文件未找到: {input_path}")

    # 顶层结果结构
    result: Dict[str, Any] = {
        "format_version": "1.0",
        "metadata": {
            "source_file": os.path.abspath(input_path),
            "total_lines": 0,
            "parsed_lines": 0,
            "key_value_pairs": 0,
            "tables_count": 0,
            "sections_count": 0,
            "warnings": [],
        },
        "sections": [],
        "data": [],
        "tables": [],
        "footer": [],
        # 兼容字段：与 footer 内容一致，减少使用方差异
        "footer_text": [],
    }

    # 解析状态
    current_section: Optional[Dict[str, Any]] = None
    current_table: Optional[Dict[str, Any]] = None
    table_headers: Optional[List[str]] = None
    table_title: Optional[str] = None
    table_description: List[str] = []
    in_table: bool = False
    pre_table_lines: List[str] = []  # 表格前的文字，最后一行作为标题，其余作为说明

    last_data_line_no: int = 0
    total_lines: int = 0

    # 第一遍：主解析（流式读取）
    try:
        with io.open(input_path, "r", encoding=encoding, errors=errors) as reader:
            for line_no, raw_line in enumerate(reader, 1):
                total_lines = line_no
                line = raw_line.rstrip("\r\n")
                stripped = line.strip()

                # 进度反馈
                if progress_interval and (line_no % progress_interval == 0):
                    logging.info("已处理行数: %d", line_no)

                # 识别节段分隔符
                if stripped and looks_like_separator_line(stripped):
                    # 在节段切换之前，若有未完成表格则先结束
                    finalized_table = _finalize_current_table(current_table, table_title, table_description)
                    if finalized_table:
                        # 将表格挂到当前节段与顶层
                        if current_section is not None:
                            current_section.setdefault("tables", []).append(finalized_table)
                        result["tables"].append(finalized_table)
                        result["metadata"]["tables_count"] += 1
                    # 重置表格状态
                    current_table = None
                    table_headers = None
                    table_title = None
                    table_description = []
                    in_table = False
                    pre_table_lines = []

                    # 提取节段标题
                    section_title = extract_section_title_from_separator(stripped) or ""
                    if current_section:
                        # 关闭上一个节段
                        result["sections"].append(current_section)
                        result["metadata"]["sections_count"] += 1

                    # 打开新节段
                    current_section = {
                        "title": section_title,
                        "separator": stripped,
                        "line_number": line_no,
                        "data": [],
                        "tables": [],
                    }
                    continue

                # 解析优先级：先尝试键值对，若失败再尝试表格
                kv_pairs = parse_key_value_line(line)
                tabular_cols: List[str] = []

                if not kv_pairs:
                    tabular_cols = parse_tabular_line(line)

                # 处理表格行
                if tabular_cols:
                    result["metadata"]["parsed_lines"] += 1
                    last_data_line_no = line_no

                    # 初始化新表格
                    if table_headers is None:
                        # 预处理表格前文字：最后一行视为标题，其余为描述
                        if pre_table_lines:
                            if len(pre_table_lines) == 1:
                                table_title = pre_table_lines[0]
                                table_description = []
                            else:
                                table_title = pre_table_lines[-1]
                                table_description = pre_table_lines[:-1]
                        else:
                            table_title = ""
                            table_description = []
                        pre_table_lines = []

                        # 判断此行为表头（尽量保留原语义）
                        has_letters = any(any(ch.isalpha() for ch in col) for col in tabular_cols if col is not None)
                        # 若含字母，较可能为表头
                        if has_letters:
                            table_headers = tabular_cols[:]  # 保留空列
                        else:
                            # 生成通用列名，同时保留原列的空列位置
                            table_headers = [
                                (col if col else f"column_{idx+1}") for idx, col in enumerate(tabular_cols)
                            ]

                        current_table = {
                            "header": table_headers[:],
                            "rows": [],
                        }
                        in_table = True

                        # 若首行不是纯表头（也有可能是数据），需将该行也记入数据
                        # 判定策略：如果该行除字母外以数值/符号为主，并且下一行仍是表格，则在下一轮继续追加数据；
                        # 为了尽量保留信息，这里按“有字母即允许为表头”，否则第一行也作为数据记录。
                        if not has_letters:
                            # 将当前行作为数据行
                            row = _map_row_to_headers(tabular_cols, table_headers)
                            current_table["rows"].append(row)
                    else:
                        # 数据行：按表头映射，保持列完整
                        row = _map_row_to_headers(tabular_cols, table_headers)
                        current_table["rows"].append(row)
                    continue

                # 若不是表格行，且当前处于表格解析阶段，表示表格结束
                if in_table and not tabular_cols:
                    finalized_table = _finalize_current_table(current_table, table_title, table_description)
                    if finalized_table:
                        if current_section is not None:
                            current_section.setdefault("tables", []).append(finalized_table)
                        result["tables"].append(finalized_table)
                        result["metadata"]["tables_count"] += 1
                    # 重置表格状态
                    current_table = None
                    table_headers = None
                    table_title = None
                    table_description = []
                    in_table = False
                    # 若本行非空且不属于键值对，将其暂存为表格前文本的候选
                    if stripped and not kv_pairs and not looks_like_separator_line(stripped):
                        pre_table_lines.append(stripped)

                # 处理键值对
                if kv_pairs:
                    result["metadata"]["parsed_lines"] += 1
                    result["metadata"]["key_value_pairs"] += len(kv_pairs)
                    last_data_line_no = line_no

                    kv_data = dict(kv_pairs)
                    kv_data["line_number"] = line_no

                    result["data"].append(kv_data)
                    if current_section is not None:
                        current_section.setdefault("data", []).append(kv_data)

                    # 键值对出现意味着可能中断了“表格前文字”的连续性
                    pre_table_lines = []
                    continue

                # 普通文本行（既不是键值对也不是表格也不是分隔符），收集为潜在表格的标题/说明
                if stripped and not looks_like_separator_line(stripped):
                    pre_table_lines.append(stripped)

            # 文件结束：关闭未完成的表格与节段
            finalized_table = _finalize_current_table(current_table, table_title, table_description)
            if finalized_table:
                if current_section is not None:
                    current_section.setdefault("tables", []).append(finalized_table)
                result["tables"].append(finalized_table)
                result["metadata"]["tables_count"] += 1

            if current_section:
                result["sections"].append(current_section)
                result["metadata"]["sections_count"] += 1

    except UnicodeDecodeError as ude:
        logging.error("解码失败（encoding=%s, errors=%s）: %s", encoding, errors, ude)
        raise
    except Exception as e:
        logging.error("读取或解析文件时出错: %s", e)
        raise

    result["metadata"]["total_lines"] = total_lines

    # 第二遍：收集结尾文本（footer）
    # 定义为：最后一条“数据”（键值对或表格）之后的非空非分隔符、且解析函数认定为非键值对且非表格的行。
    footer_items: List[Dict[str, Any]] = []
    if total_lines > 0:
        try:
            with io.open(input_path, "r", encoding=encoding, errors=errors) as reader:
                for line_no, raw_line in enumerate(reader, 1):
                    line = raw_line.rstrip("\r\n")
                    if line_no <= last_data_line_no:
                        continue
                    stripped = line.strip()
                    if not stripped:
                        continue
                    if looks_like_separator_line(stripped):
                        continue
                    if parse_key_value_line(line) or parse_tabular_line(line):
                        # 若能被解析为 kv 或表格，则认为仍是数据，不作为 footer
                        continue
                    footer_items.append({"line_number": line_no, "text": stripped})
        except Exception as e:
            logging.warning("收集结尾文本时出错：%s", e)
            result["metadata"]["warnings"].append(f"footer_collection_error: {e}")

    result["footer"] = footer_items
    result["footer_text"] = footer_items  # 兼容字段

    # 写入 JSON 文件
    try:
        with io.open(output_path, "w", encoding="utf-8") as writer:
            json.dump(result, writer, ensure_ascii=False, indent=2)
        logging.info(
            "成功转换: %s 行中解析 %s 行（键值对: %s, 表格: %s） -> %s",
            result["metadata"]["total_lines"],
            result["metadata"]["parsed_lines"],
            result["metadata"]["key_value_pairs"],
            result["metadata"]["tables_count"],
            output_path,
        )
    except Exception as e:
        logging.error("写入 JSON 文件失败: %s", e)
        raise

    return result


def _map_row_to_headers(cols: List[str], headers: List[str]) -> Dict[str, str]:
    """
    将一行表格列映射为字典，保持列完整：
    - 保留所有列（包括空列）
    - 若列数超出表头，生成 column_N 作为补充表头
    - 若列数少于表头，补齐缺失列为空字符串

    Args:
        cols: 当前数据行的列列表（保留空列）
        headers: 表头列表（保留空列与原始文本）

    Returns:
        row 字典
    """
    row: Dict[str, str] = {}

    # 扩展表头以涵盖更多列（不覆盖原始表头）
    if len(cols) > len(headers):
        extra_count = len(cols) - len(headers)
        headers.extend([f"column_{len(headers) + i + 1}" for i in range(extra_count)])

    # 映射列到表头
    for idx, cell in enumerate(cols):
        header = headers[idx] if idx < len(headers) else f"column_{idx + 1}"
        row[header] = cell if cell is not None else ""

    # 补齐缺失列
    for idx in range(len(cols), len(headers)):
        row[headers[idx]] = ""

    return row


# -----------------------------
# 命令行接口
# -----------------------------
def build_arg_parser() -> argparse.ArgumentParser:
    """
    构建命令行参数解析器。
    """
    epilog = (
        "示例:\n"
        "  python log_to_json.py input.rpt output.json\n"
        "  python log_to_json.py -e gbk --errors replace --progress 1000 in.log out.json\n"
    )
    parser = argparse.ArgumentParser(
        description="将日志文件转换为 JSON 格式，尽量保留原始语义结构（节段、键值对、表格、尾注）。",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=epilog,
    )
    parser.add_argument("input", help="输入日志文件路径")
    parser.add_argument("output", help="输出 JSON 文件路径")
    parser.add_argument(
        "-e",
        "--encoding",
        default="utf-8",
        help="输入文件编码（默认: utf-8）",
    )
    parser.add_argument(
        "--errors",
        default="ignore",
        choices=["strict", "ignore", "replace"],
        help="编码错误处理策略（默认: ignore）",
    )
    parser.add_argument(
        "--progress",
        type=int,
        default=0,
        metavar="N",
        help="每处理 N 行输出一次进度日志（默认: 0，关闭）",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=0,
        help="增加日志详细程度，可叠加使用（-v 或 -vv）",
    )
    return parser


def main() -> None:
    """主函数：解析参数并执行转换。"""
    parser = build_arg_parser()
    args = parser.parse_args()

    setup_logging(args.verbose)

    try:
        convert_to_json(
            args.input,
            args.output,
            encoding=args.encoding,
            errors=args.errors,
            progress_interval=args.progress,
        )
        print(f"转换完成: {args.input} -> {args.output}")
    except FileNotFoundError as fnf:
        logging.error("%s", fnf)
        sys.exit(2)
    except PermissionError as pe:
        logging.error("权限错误: %s", pe)
        sys.exit(3)
    except Exception as e:
        logging.error("转换失败: %s", e)
        sys.exit(1)


if __name__ == "__main__":
    main()