#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
表格日志转 JSON 转换器（专注 ASCII 表格）
- 支持多表识别（+ - | 边框 或 仅 | 分隔）
- [已更新] 支持K/V键值对提取
- 自动识别表头（= 分隔行或启发式）
- 保留行列结构，空单元格不丢失
- 基于列进行数据类型推断（int/float/timestamp/text）
- 流式读取，避免一次性加载大文件
"""
import argparse
import json
import logging
import re
import sys
from collections import deque
from datetime import datetime
from typing import Any, Dict, Iterable, List, Optional, Tuple


def setup_logging(verbose: bool = False):
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


# ---------------------------
# 低层解析：边框/行/单元格
# ---------------------------

BORDER_SEG_RE = re.compile(r"^\+(?:(?:[-=]+)\+)+$")  # +---+===+---+
PIPE_ROW_RE = re.compile(r"^\|.*\|$")  # | a | b |

# [新增] 用于识别 Key: Value 对的正则表达式
# 匹配 "Key (含空格/.-): Value (任意内容)"
KV_RE = re.compile(r"^\s*([\w\s.-]+?)\s*:\s*(.*)$")


def is_border_line(line: str) -> Tuple[bool, bool]:
    """
    判断是否为表格边框行。
    返回 (is_border, is_header_sep)，其中 is_header_sep 表示是否使用 '=' 分隔（常用于表头下方）
    """
    s = line.rstrip("\r\n")
    if not BORDER_SEG_RE.match(s):
        return False, False
    # 判断是否为 header 分隔（含 '=' 且 '=' 比 '-' 多）
    is_header = ("=" in s) and (s.count("=") >= s.count("-"))
    return True, is_header


def is_pipe_row(line: str) -> bool:
    """判断是否为以 '|' 分隔的行（行首行尾均为 '|'）"""
    s = line.rstrip("\r\n")
    return bool(PIPE_ROW_RE.match(s))


def parse_pipe_row(line: str) -> List[str]:
    """
    将以 | 分隔的行解析为列，保留空列并去除两端空白。
    例: "| a |  | c |" -> ["a", "", "c"]
    """
    s = line.strip()
    if s.startswith("|") and s.endswith("|"):
        inner = s[1:-1]
        parts = inner.split("|")
        return [p.strip() for p in parts]
    # 非严格 | 包裹的情况，尽量解析
    parts = [p.strip() for p in line.split("|")]
    return parts if len(parts) > 1 else []


# ---------------------------
# 类型识别与转换
# ---------------------------

INT_RE = re.compile(r"^[+-]?\d+$")
FLOAT_RE = re.compile(r"^[+-]?((\d+\.\d*)|(\.\d+)|(\d+))(e[+-]?\d+)?$", re.IGNORECASE)


def try_parse_timestamp(s: str) -> Optional[datetime]:
    """尝试解析时间戳，常见格式支持；解析成功返回 datetime，否则 None"""
    s = s.strip()
    if not s:
        return None

    # 1) Python 内置 ISO 格式
    try:
        # fromisoformat 支持 YYYY-MM-DD, YYYY-MM-DDTHH:MM:SS[.ffffff][+HH:MM]
        return datetime.fromisoformat(s)
    except Exception:
        pass

    # 2) 常见格式列表
    fmts = [
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M:%S,%f",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d",
        "%Y/%m/%d %H:%M:%S",
        "%Y/%m/%d",
        "%d/%m/%Y %H:%M:%S",
        "%d/%m/%Y",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M:%S.%f",
    ]
    for fmt in fmts:
        try:
            return datetime.strptime(s, fmt)
        except Exception:
            continue

    return None


def classify_value(raw: str) -> Tuple[Any, str]:
    """
    将字符串值转换为合适的类型，并返回 (typed_value, type_label)。
    type_label ∈ {'null','int','float','timestamp','text'}
    """
    if raw is None:
        return None, "null"
    s = raw.strip()
    if s == "":
        return None, "null"

    # int
    if INT_RE.match(s):
        try:
            return int(s), "int"
        except Exception:
            pass

    # float
    if FLOAT_RE.match(s):
        try:
            return float(s), "float"
        except Exception:
            pass

    # timestamp
    dt = try_parse_timestamp(s)
    if dt is not None:
        # 输出 ISO 8601 统一格式
        return dt.isoformat(), "timestamp"

    # fallback text
    return s, "text"


def merge_type(prev: str, new: str) -> str:
    """
    合并列类型：
    - 仅 int -> int
    - int/float 混合 -> float
    - 全部 timestamp/可空 -> timestamp
    - 其他混合 -> text
    """
    if prev == new:
        return prev
    if prev == "null":
        return new
    if new == "null":
        return prev

    pair = {prev, new}
    if pair <= {"int"}:
        return "int"
    if pair <= {"int", "float"}:
        return "float"
    if pair <= {"timestamp"}:
        return "timestamp"

    # 其他任意混合都退化到 text
    return "text"


# ---------------------------
# 表构建器
# ---------------------------

class TableBuilder:
    def __init__(self, start_line: int, title: Optional[str], desc_lines: List[str]):
        self.start_line = start_line
        self.end_line: Optional[int] = None
        self.title = title
        self.description = " ".join(desc_lines) if desc_lines else None

        self.rows_raw: List[List[str]] = []
        self.header_row_idx: Optional[int] = None
        self.saw_header_sep: bool = False  # 是否见到 '=' 分隔边框
        self.col_count: int = 0

        # 完成后生成
        self.header: List[str] = []
        self.column_types: Dict[str, str] = {}

    def add_row(self, cols: List[str]):
        self.rows_raw.append(cols)
        self.col_count = max(self.col_count, len(cols))

    def mark_header_sep(self):
        self.saw_header_sep = True
        if self.header_row_idx is None and self.rows_raw:
            # 边框 '=' 出现在首行与数据之间，默认第一行是表头
            self.header_row_idx = 0

    def set_end_line(self, line_no: int):
        self.end_line = line_no

    def _pad_rows(self):
        for r in self.rows_raw:
            if len(r) < self.col_count:
                r += [""] * (self.col_count - len(r))

    def _infer_header(self):
        if self.header_row_idx is not None:
            header = self.rows_raw[self.header_row_idx]
        else:
            # 启发式：若第一行包含较多字母，且第二行更像数据，则当作表头
            header = None
            if self.rows_raw:
                first = self.rows_raw[0]
                second = self.rows_raw[1] if len(self.rows_raw) > 1 else None

                def score_alpha(cols: List[str]) -> int:
                    return sum(1 for c in cols if any(ch.isalpha() for ch in c))

                def score_numeric(cols: List[str]) -> int:
                    return sum(1 for c in cols if INT_RE.match(c.strip()) or FLOAT_RE.match(c.strip()))

                if second is not None:
                    if score_alpha(first) >= max(1, len(first) // 2) and score_numeric(second) >= 1:
                        self.header_row_idx = 0
                        header = first

            if header is None:
                # 无法确认表头：生成通用列名
                header = [f"column_{i+1}" for i in range(self.col_count)]

        # 清洗表头名，避免空字符串
        cleaned = []
        used = set()
        for i, h in enumerate(header):
            name = (h or "").strip() or f"column_{i+1}"
            # 去除内部空白，保留空格但压缩
            name = re.sub(r"\s+", " ", name)
            # 避免重复
            base = name
            j = 1
            while name in used:
                j += 1
                name = f"{base}_{j}"
            used.add(name)
            cleaned.append(name)

        self.header = cleaned

    def finalize(self) -> Dict[str, Any]:
        self._pad_rows()
        self._infer_header()

        # 准备数据行索引
        data_start = 0 if self.header_row_idx is None else (self.header_row_idx + 1)

        rows_json: List[Dict[str, Any]] = []
        col_types: List[str] = ["null"] * len(self.header)

        for idx, raw_row in enumerate(self.rows_raw):
            # 跳过表头行
            if idx < data_start:
                continue

            row_obj: Dict[str, Any] = {}
            for c, cell in enumerate(raw_row[: len(self.header)]):
                val, t = classify_value(cell)
                col_types[c] = merge_type(col_types[c], t)
                row_obj[self.header[c]] = val
            rows_json.append(row_obj)

        # 列类型映射
        self.column_types = {self.header[i]: col_types[i] for i in range(len(self.header))}

        table_obj: Dict[str, Any] = {
            "start_line": self.start_line,
            "end_line": self.end_line,
            "header": self.header,
            "column_types": self.column_types,
            "rows": rows_json,
        }
        if self.title:
            table_obj["title"] = self.title
        if self.description:
            table_obj["description"] = self.description
        return table_obj


# ---------------------------
# 主转换逻辑（流式）
# ---------------------------

def convert_to_json(input_path: str, output_path: str) -> None:
    """
    从 ASCII 表格日志解析为 JSON。
    - [已更新] 提取顶层 K/V 对
    - 识别 +-| 边框表
    - 兼容仅 | 的表
    - 自动识别表头
    - 多表聚合
    """
    tables: List[Dict[str, Any]] = []
    metadata: Dict[str, Any] = {
        "source_file": input_path,
        "total_lines": 0,
        "tables_count": 0,
        "rows_total": 0,
        "cells_total": 0,
        "key_value_pairs": {},  # [修改] 新增 K/V 存储
    }

    current: Optional[TableBuilder] = None
    in_table: bool = False
    last_border_was_header_sep: bool = False

    # 最近若干非空行用于推断表格标题/说明
    pre_lines: deque[str] = deque(maxlen=5)

    def flush_current(line_no: int):
        nonlocal current, in_table
        if current is not None:
            current.set_end_line(line_no)
            table_obj = current.finalize()
            tables.append(table_obj)
            # 更新元数据
            metadata["tables_count"] += 1
            metadata["rows_total"] += len(table_obj["rows"])
            for r in table_obj["rows"]:
                metadata["cells_total"] += len(r)
        current = None
        in_table = False

    with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
        for line_no, line in enumerate(f, start=1):
            metadata["total_lines"] = line_no
            stripped = line.rstrip("\r\n")

            # 空行：可能结束当前表
            if not stripped.strip():
                if in_table:
                    flush_current(line_no)
                pre_lines.clear()
                continue

            # 边框识别
            is_border, is_header_sep = is_border_line(stripped)

            # 行识别（| 包裹）
            is_row = is_pipe_row(stripped)

            if is_border:
                # 开始或继续表
                if not in_table:
                    # 提取标题与说明（最近非空连续行）
                    if len(pre_lines) == 0:
                        title = None
                        desc = []
                    elif len(pre_lines) == 1:
                        title = pre_lines[-1]
                        desc = []
                    else:
                        title = pre_lines[-1]
                        desc = list(pre_lines)[:-1]
                    pre_lines.clear()
                    current = TableBuilder(start_line=line_no, title=title, desc_lines=desc)
                    in_table = True
                    last_border_was_header_sep = False
                else:
                    # 继续表：若是 '=' 分隔，标记表头
                    pass

                if current is not None and is_header_sep:
                    current.mark_header_sep()
                    last_border_was_header_sep = True
                else:
                    last_border_was_header_sep = False

                continue

            if is_row:
                # 若行出现但前面没有边框，也视作 "仅 |" 表格
                if not in_table:
                    # 同样使用 pre_lines 推断标题
                    if len(pre_lines) == 0:
                        title = None
                        desc = []
                    elif len(pre_lines) == 1:
                        title = pre_lines[-1]
                        desc = []
                    else:
                        title = pre_lines[-1]
                        desc = list(pre_lines)[:-1]
                    pre_lines.clear()
                    current = TableBuilder(start_line=line_no, title=title, desc_lines=desc)
                    in_table = True
                    last_border_was_header_sep = False

                cols = parse_pipe_row(stripped)
                if current is not None:
                    current.add_row(cols)
                continue

            # ---------------------------------
            # [修改] K/V 对与普通文本处理
            # ---------------------------------
            
            # 其他非表格文本：若当前在表中且遇到非表格内容，则结束当前表
            if in_table:
                flush_current(line_no)

            # 检查是否为 K/V 对
            kv_match = KV_RE.match(stripped)
            if kv_match:
                key = kv_match.group(1).strip()
                value_str = kv_match.group(2).strip()
                
                # 复用类型分类器
                value, _ = classify_value(value_str)
                
                # 特殊处理：如果原始值是空字符串，classify 会返回 (None, 'null')
                # 但我们希望在 K/V 中保留空字符串 ""
                if value_str == "" and value is None:
                    value = ""

                metadata["key_value_pairs"][key] = value
                
                # K/V 对不应被视为表格标题，清空 pre_lines
                pre_lines.clear() 
            
            # 收集用于可能的标题/说明（保持非空且非K/V的文本）
            elif stripped.strip():
                pre_lines.append(stripped.strip())
            
            # ---------------------------------
            # [修改结束]
            # ---------------------------------

        # 文件结束，冲刷最后一个表
        if in_table:
            flush_current(metadata["total_lines"] + 1)

    result = {
        "metadata": metadata,
        "tables": tables,
    }

    with open(output_path, "w", encoding="utf-8") as out:
        json.dump(result, out, ensure_ascii=False, indent=2)
    logging.info(f"完成：共解析 {metadata['tables_count']} 张表和 {len(metadata['key_value_pairs'])} 个K/V对，输出 {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="将 ASCII 表格日志转换为 JSON（支持多表、K/V对、自动表头、类型推断）" # [修改] 更新描述
    )
    parser.add_argument("input", help="输入表格日志文件路径")
    parser.add_argument("output", help="输出 JSON 文件路径")
    parser.add_argument("-v", "--verbose", action="store_true", help="启用详细日志")
    args = parser.parse_args()

    setup_logging(args.verbose)

    try:
        convert_to_json(args.input, args.output)
        print(f"转换完成: {args.input} -> {args.output}")
    except Exception as e:
        logging.error(f"转换失败: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

    