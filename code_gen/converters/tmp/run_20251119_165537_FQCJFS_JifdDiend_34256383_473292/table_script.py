from typing import Dict, List, Any
import re
import json

def process_table_block(content: str) -> Dict[str, Any] | None:
    def parse_separator_line(line: str) -> List[int]:
        """解析分隔线，提取列的起始和结束索引"""
        indices = []
        start = None
        for i, char in enumerate(line):
            if char == '+':
                if start is not None:
                    indices.append((start, i))
                start = i + 1
        return indices

    def extract_logical_rows(lines: List[str], column_indices: List[int]) -> List[List[str]]:
        """根据列索引切分逻辑行，并合并跨行单元格"""
        logical_rows = []
        current_row = None

        for line in lines:
            if not line.strip() or line.startswith('+'):  # 跳过分隔线或空行
                if current_row is not None:
                    logical_rows.append(current_row)
                    current_row = None
                continue

            row = [line[start:end].strip() for start, end in column_indices]
            if current_row is None:
                current_row = row
            else:
                # 合并当前行到上一行
                current_row = [curr + ' ' + cell if cell else curr for curr, cell in zip(current_row, row)]

        if current_row is not None:
            logical_rows.append(current_row)

        return logical_rows

    def merge_multiline_headers(header_lines: List[List[str]]) -> List[str]:
        """合并多行表头，用 '/' 连接"""
        headers = [''] * len(header_lines[0])
        for line in header_lines:
            headers = [h + ('/' if h else '') + cell for h, cell in zip(headers, line)]
        return headers

    lines = content.splitlines()
    separator_pattern = re.compile(r'^\s*\+[-=]+\+$')  # 匹配分隔线
    double_separator_pattern = re.compile(r'^\s*\+===+\+$')  # 匹配双线分隔线

    # 找到所有分隔线的索引
    separator_indices = [i for i, line in enumerate(lines) if separator_pattern.match(line)]
    if len(separator_indices) < 2:
        return None  # 至少需要两条分隔线才能构成表格

    # 提取列索引
    column_indices = parse_separator_line(lines[separator_indices[0]])

    # 提取标题（如果存在）
    title = None
    if separator_indices[0] > 0 and not lines[separator_indices[0] - 1].startswith('+'):
        title = lines[separator_indices[0] - 1].strip()

    # 提取表头
    header_lines = []
    header_start = separator_indices[0] + 1
    header_end = separator_indices[1]
    for i in range(header_start, header_end):
        if double_separator_pattern.match(lines[i]):
            break
        header_lines.append([lines[i][start:end].strip() for start, end in column_indices])

    headers = merge_multiline_headers(header_lines)

    # 提取数据行
    data_start = separator_indices[1] + 1
    data_end = separator_indices[-1]
    logical_rows = extract_logical_rows(lines[data_start:data_end], column_indices)

    # 构建输出
    rows = []
    for row in logical_rows:
        row_data = {}
        for header, cell in zip(headers, row):
            # 尝试将数值转换为浮点数，否则保留字符串
            try:
                value = float(cell) if cell else None
            except ValueError:
                value = cell if cell else None
            row_data[header] = value
        rows.append(row_data)

    return {
        "blockType": "Table",
        "title": title,
        "headers": headers,
        "rows": rows,
        "id": 1
    }