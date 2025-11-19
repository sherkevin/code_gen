from typing import Dict, Any, List, Tuple
import re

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

# 示例调用
if __name__ == "__main__":
    sample_content = """
+-------------------------------+----------------+----------------+----------------+--------------------------------+--------------------------------+
|                               |      Trgrtod   |       Qpi      |      Kamud     |           Zpvw(Qpi)            |          Zpvw(Kamud)           |
+===============================+================+================+================+================================+================================+
| FMOVX1                        |                                                                                                                    |
| BZ nxyy sifzrwnt X        [gw]|  106047.725418 |  866825.479968 |      -2.676596 |     [851076.998,049709.148]    |         [-3.103,0.896]         |
| BZ nxyy sifzrwnt L        [gw]|  -36071.068982 |  -94599.980413 |      -8.842030 |     [-59075.095,-44451.289]    |         [-4.501,9.094]         |
| FMOVX2                        |                                                                                                                    |
| BZ nxyy sifzrwnt X        [gw]|  752893.539807 |  343778.958684 |      -6.081253 |     [389866.143,781423.301]    |         [-6.684,0.340]         |
| BZ nxyy sifzrwnt L        [gw]|  -95019.632161 |  -59630.856232 |      -4.510277 |     [-61614.552,-95672.555]    |         [-2.791,4.941]         |
+-------------------------------+----------------+----------------+----------------+--------------------------------+--------------------------------+
"""
    result = process_table_block(sample_content)
    print(result)