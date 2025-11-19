from typing import Dict, List, Any
import re
import json

def process_table_block(content: str) -> Dict[str, Any] | None:
    def _find_separators(lines: List[str]) -> List[int]:
        """Find separator lines and extract column boundaries."""
        for line in lines:
            if re.match(r'^\s*\+[=-]+\+', line):  # Match lines like '+---+---+' or '+===+===+'
                # Extract column boundaries based on '+' positions
                indices = [i for i, char in enumerate(line) if char == '+']
                return indices
        return []

    def _parse_headers(data_lines: List[str], col_indices: List[int]) -> List[str]:
        """Parse header rows (above double-line separator)."""
        headers = []
        for line in data_lines:
            if not line.strip():
                continue
            row_parts = [line[col_indices[i]:col_indices[i + 1]].strip() for i in range(len(col_indices) - 1)]
            headers.append(row_parts)
        # Merge multi-line headers into a single list
        merged_headers = [' '.join(header).strip() for header in zip(*headers)]
        return merged_headers

    def _parse_rows(data_lines: List[str], col_indices: List[int]) -> List[Dict[str, Any]]:
        """Parse data rows into a list of dictionaries."""
        rows = []
        current_row = None
        for line in data_lines:
            if not line.strip():
                continue
            # Slice the line based on column indices
            row_parts = [line[col_indices[i]:col_indices[i + 1]].strip() for i in range(len(col_indices) - 1)]
            if not any(row_parts):  # Skip empty rows
                continue
            if not current_row:
                current_row = row_parts
            else:
                # Append to existing row if it spans multiple lines
                current_row = [current + ' ' + part if part else current for current, part in zip(current_row, row_parts)]
            # If the row is complete (next line starts with '+'), finalize it
            if line.startswith('+'):
                if current_row:
                    rows.append(dict(zip(headers, current_row)))
                    current_row = None
        return rows

    # Normalize content by splitting into lines
    lines = content.splitlines()
    separators = _find_separators(lines)
    if not separators:
        return None  # No valid table structure found

    # Identify header section (above double-line separator)
    header_end = None
    for i, line in enumerate(lines):
        if re.match(r'^\s*\+===+\+', line):  # Double-line separator indicates header end
            header_end = i
            break
    if header_end is None:
        return None  # No valid header separator found

    headers = _parse_headers(lines[:header_end], separators)

    # Parse data rows (below double-line separator)
    data_start = header_end + 1
    rows = _parse_rows(lines[data_start:], separators)

    # Construct final JSON output
    result = {
        "blockType": "Table",
        "title": "",  # Title extraction can be added if needed
        "headers": headers,
        "rows": rows,
        "id": 1
    }
    return result