from typing import Dict, List, Any
import re


def process_table_block(content: str) -> Dict[str, Any] | None:
    """
    解析 ASCII 表格块，返回标准化的 JSON 结构。
    """
    # 去除首尾空白行
    lines = content.strip().splitlines()
    if not lines:
        return None

    # 识别表格边界
    header_rows = []
    data_rows = []
    separator_found = False
    column_widths = []

    for i, line in enumerate(lines):
        stripped_line = line.strip()

        # 检测分隔线（含 `=` 的行）
        if re.match(r"^\+[-=]+', stripped_line):
            separator_found = True
            continue

        # 分隔线之前为表头，之后为数据
        if not separator_found:
            if stripped_line.startswith("|"):
                header_rows.append(stripped_line)
        else:
            if stripped_line.startswith("|"):
                data_rows.append(stripped_line)

    # 如果没有找到分隔线或表头为空，直接返回 None
    if not separator_found or not header_rows:
        return None

    # 提取列宽（从第一行分隔线获取）
    separator_line = lines[1].strip()  # 第二行通常是分隔线
    column_widths = [len(part) for part in re.split(r"\+|\|", separator_line) if part]

    # 处理多层表头
    headers = []
    for row in header_rows:
        parts = [part.strip() for part in re.split(r"\|", row)[1:-1]]  # 去掉首尾空列
        headers.append(parts)

    # 合并多层表头
    final_headers = []
    max_cols = max(len(row) for row in headers)
    for col_idx in range(max_cols):
        header_parts = []
        for row in headers:
            if col_idx < len(row) and row[col_idx]:
                header_parts.append(row[col_idx])
        final_header = " / ".join(header_parts).strip()
        final_headers.append(final_header if final_header else f"Col{col_idx + 1}")

    # 验证表头是否全为数字
    if all(re.match(r"^-?\d+(\.\d+)?$", header) for header in final_headers):
        return None

    # 提取数据行
    rows_data = []
    for row in data_rows[:10]:  # 限制最多 10 行数据
        parts = [part.strip() for part in re.split(r"\|", row)[1:-1]]
        # 确保列数一致，缺失补空字符串
        if len(parts) < len(final_headers):
            parts.extend([""] * (len(final_headers) - len(parts)))
        rows_data.append(dict(zip(final_headers, parts)))

    # 构造最终输出
    result = {
        "blockType": "Table",
        "title": None,  # 标题可选，此处无标题
        "headers": final_headers,
        "rows": rows_data,
        "id": 1,  # 示例 ID
    }

    return result


# 测试代码
if __name__ == "__main__":
    sample_1 = """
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
    result = process_table_block(sample_1)
    print(result)