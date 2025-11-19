from typing import Dict, List, Any
import re

def process_table_block(content: str) -> Dict[str, Any] | None:
    """
    解析 ASCII 表格内容并返回标准化的 JSON 格式。
    
    参数:
        content (str): 包含表格内容的字符串。
        
    返回:
        Dict[str, Any]: 解析后的表格数据，或 None（如果无法解析）。
    """
    # 清理输入内容
    lines = [line.rstrip() for line in content.splitlines() if line.strip()]
    if not lines:
        return None

    # 辅助函数：提取列分割索引
    def extract_column_indices(line: str) -> List[int]:
        """根据 +---+---+ 的结构提取列分割点索引"""
        indices = []
        for match in re.finditer(r'\+', line):
            indices.append(match.start())
        return indices

    # 辅助函数：按列分割行
    def split_row(row: str, indices: List[int]) -> List[str]:
        """根据列分割索引提取每一列的内容"""
        columns = []
        for i in range(len(indices) - 1):
            start, end = indices[i], indices[i + 1]
            column = row[start:end].strip()
            columns.append(column)
        return columns

    # 找到表头和数据分隔线
    header_rows = []
    data_rows = []
    separator_found = False
    column_indices = None

    for line in lines:
        if line.startswith('+') and '=' in line:  # 分隔线
            separator_found = True
            continue

        if line.startswith('|'):  # 数据行或表头行
            if not separator_found:
                header_rows.append(line)
            else:
                data_rows.append(line)

        elif line.startswith('+') and '-' in line:  # 边界线
            if column_indices is None:
                column_indices = extract_column_indices(line)

    # 检查是否找到分隔线
    if not separator_found or not header_rows or not data_rows:
        return None

    # 提取多层表头
    headers = []
    for row in header_rows:
        columns = split_row(row, column_indices)
        headers.append(columns)

    # 拼接多层表头
    final_headers = []
    max_cols = max(len(row) for row in headers)
    for col_idx in range(max_cols):
        header_parts = []
        for level in headers:
            if col_idx < len(level) and level[col_idx].strip():
                header_parts.append(level[col_idx].strip())
        final_header = " / ".join(header_parts) if header_parts else f"Col{col_idx + 1}"
        final_headers.append(final_header)

    # 验证表头是否有效
    if all(header.replace(" / ", "").isdigit() for header in final_headers):
        return None

    # 提取数据行
    rows = []
    for row in data_rows[:10]:  # 限制输出前 10 行
        columns = split_row(row, column_indices)
        row_data = {}
        for idx, header in enumerate(final_headers):
            value = columns[idx] if idx < len(columns) else ""
            row_data[header] = value.strip()
        rows.append(row_data)

    # 构建最终结果
    result = {
        "blockType": "Table",
        "title": None,
        "headers": final_headers,
        "rows": rows,
        "id": 1  # 假设 ID 固定为 1
    }
    return result


# 示例调用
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