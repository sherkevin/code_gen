from typing import Dict, List, Any
import re

def process_table_block(content: str) -> Dict[str, Any] | None:
    def _find_separator_indices(line: str) -> List[int]:
        """Find the indices of column separators based on '+' and '-'."""
        indices = []
        for match in re.finditer(r'\+', line):
            indices.append(match.start())
        return indices

    def _calculate_column_widths(sep_line: str) -> List[int]:
        """Calculate the start and end indices of each column."""
        indices = _find_separator_indices(sep_line)
        widths = [(indices[i], indices[i + 1]) for i in range(len(indices) - 1)]
        return widths

    def _slice_row(row: str, col_widths: List[int]) -> List[str]:
        """Slice a row into columns based on precomputed column widths."""
        return [row[start:end].strip() for start, end in col_widths]

    def _is_header_row(row: str) -> bool:
        """Check if a row is part of the header (contains only letters or symbols)."""
        return not re.match(r'^\s*\d', row)

    def _merge_multiline_headers(header_rows: List[List[str]]) -> List[str]:
        """Merge multi-line headers into a single list of headers."""
        max_cols = max(len(row) for row in header_rows)
        merged_headers = []
        for col_idx in range(max_cols):
            parts = []
            for row in header_rows:
                if col_idx < len(row) and row[col_idx].strip():
                    parts.append(row[col_idx].strip())
            merged_headers.append(" / ".join(parts) if parts else f"Col{col_idx + 1}")
        return merged_headers

    def _parse_data_rows(data_rows: List[List[str]], headers: List[str]) -> List[Dict[str, Any]]:
        """Parse data rows into dictionaries with headers as keys."""
        parsed_rows = []
        for row in data_rows:
            row_dict = {}
            for idx, header in enumerate(headers):
                value = row[idx] if idx < len(row) else ""
                # Attempt to convert numeric values
                try:
                    value = float(value) if "." in value else int(value)
                except ValueError:
                    pass
                row_dict[header] = value
            parsed_rows.append(row_dict)
        return parsed_rows

    lines = content.splitlines()
    if not lines:
        return None

    # Step 1: Identify table structure
    sep_lines = [i for i, line in enumerate(lines) if re.match(r'^\s*\+[-=]+\+', line)]
    if not sep_lines:
        return None  # No valid table structure found

    # Assume the first separator line defines column widths
    col_widths = _calculate_column_widths(lines[sep_lines[0]])

    # Step 2: Separate header and data rows
    header_rows = []
    data_rows = []
    in_header = True

    for line in lines:
        if re.match(r'^\s*\+[-=]+\+', line):  # Separator line
            in_header = False
            continue
        if not line.strip():
            continue  # Skip empty lines

        sliced_row = _slice_row(line, col_widths)
        if in_header:
            header_rows.append(sliced_row)
        else:
            data_rows.append(sliced_row)

    # Step 3: Merge multi-line headers
    headers = _merge_multiline_headers(header_rows)

    # Step 4: Parse data rows
    parsed_data = _parse_data_rows(data_rows, headers)

    # Step 5: Construct output JSON
    return {
        "blockType": "Table",
        "title": None,  # Title extraction not implemented here
        "headers": headers,
        "rows": parsed_data[:10],  # Limit to first 10 rows
        "id": 1  # Placeholder ID
    }

# Example usage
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