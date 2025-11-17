"""
Table 块处理脚本
自动生成：处理 96 个 Table 块
"""
from typing import Dict, Any, List

def process_table_block_11(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 11
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_12(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 12
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_13(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 13
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_14(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 14
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_15(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 15
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_16(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 16
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_17(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 17
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_18(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 18
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_19(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 19
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_21(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 21
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_22(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 22
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_23(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 23
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_24(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 24
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_25(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 25
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_26(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 26
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_27(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 27
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_28(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 28
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_29(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 29
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_32(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 32
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_33(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 33
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_35(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 35
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_36(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 36
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_39(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 39
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_40(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 40
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_42(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 42
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_43(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 43
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_45(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 45
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_46(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 46
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_47(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 47
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_48(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 48
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_49(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 49
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_50(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 50
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_51(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 51
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_52(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 52
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_53(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 53
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_55(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 55
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_56(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 56
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_57(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 57
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_58(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 58
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_59(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 59
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_60(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 60
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_61(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 61
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_62(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 62
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_63(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 63
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_66(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 66
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_67(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 67
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_69(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 69
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_70(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 70
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_73(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 73
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_74(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 74
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_76(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 76
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_77(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 77
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_80(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 80
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_81(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 81
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_82(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 82
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_85(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 85
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_86(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 86
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_89(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 89
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_90(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 90
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_95(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 95
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_96(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 96
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_99(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 99
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_100(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 100
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_102(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 102
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_103(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 103
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_104(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 104
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_109(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 109
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_110(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 110
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_113(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 113
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_114(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 114
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_119(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 119
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_120(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 120
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_123(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 123
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_124(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 124
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_126(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 126
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_127(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 127
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_128(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 128
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_133(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 133
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_134(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 134
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_137(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 137
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_138(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 138
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_143(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 143
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_144(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 144
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_147(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 147
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_148(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 148
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_150(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 150
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_151(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 151
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_152(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 152
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_157(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 157
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_158(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 158
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_161(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 161
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_162(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 162
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_167(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 167
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_168(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 168
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_171(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 171
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

def process_table_block_172(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 Table 块 172
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 Table output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "Table",
        "title": None,
        "headers": [],
        "rows": [],
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析表格
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_rows = []
    
    for line in block_lines:
        stripped = line.strip()
        if table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append(columns)
    
    if table_rows:
        # 第一行作为表头（如果看起来像表头）
        first_row = table_rows[0]
        has_letters = any(any(c.isalpha() for c in col) for col in first_row)
        
        if has_letters:
            result["headers"] = first_row
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows[1:]
            ]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(first_row))]
            result["rows"] = [
                {result["headers"][i]: col for i, col in enumerate(row)}
                for row in table_rows
            ]
    
    return result

