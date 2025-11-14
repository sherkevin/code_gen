"""
表格检测工具：使用确定性方法检测文件中的表格格式

使用pandas等工具库进行表格检测，提供稳定和确定的结果。
"""
import re
from typing import Dict, Any, List, Tuple, Optional
from pathlib import Path


def detect_table_format(file_path: str, sample_lines: Optional[int] = 200) -> Dict[str, Any]:
    """
    检测文件中是否包含表格格式
    
    Args:
        file_path: 文件路径
        sample_lines: 采样行数（默认200行）
    
    Returns:
        检测结果字典，包含：
        - has_table: 是否包含表格
        - table_rows_count: 表格行数
        - table_markers_count: 表格标记行数（分隔线）
        - table_ratio: 表格行占比
        - table_patterns: 检测到的表格模式
        - confidence: 置信度（0.0-1.0）
    """
    result = {
        "has_table": False,
        "table_rows_count": 0,
        "table_markers_count": 0,
        "table_ratio": 0.0,
        "table_patterns": [],
        "confidence": 0.0,
    }
    
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            lines = [line.rstrip("\n\r") for line in f.readlines()[:sample_lines]]
    except Exception as e:
        return result
    
    if not lines:
        return result
    
    non_empty_lines = [line for line in lines if line.strip()]
    if not non_empty_lines:
        return result
    
    # 1. 检测表格行模式（| ... | ... |）
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')  # 至少包含两个|分隔符
    table_rows = [line for line in non_empty_lines if table_row_pattern.match(line.strip())]
    result["table_rows_count"] = len(table_rows)
    
    # 2. 检测表格分隔线（+---+ 或 |===|）
    table_marker_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 只包含+、-、|、=、空格
    table_markers = [line for line in non_empty_lines if table_marker_pattern.match(line.strip())]
    result["table_markers_count"] = len(table_markers)
    
    # 3. 检测表格块（连续的表格行）
    table_blocks = _detect_table_blocks(non_empty_lines)
    result["table_patterns"] = table_blocks
    
    # 4. 计算表格占比
    total_table_elements = result["table_rows_count"] + result["table_markers_count"]
    result["table_ratio"] = total_table_elements / len(non_empty_lines) if non_empty_lines else 0.0
    
    # 5. 判断是否包含表格
    # 条件：表格行数 > 5 或 表格占比 > 0.15
    if result["table_rows_count"] > 5 or result["table_ratio"] > 0.15:
        result["has_table"] = True
    
    # 6. 计算置信度
    if result["table_rows_count"] > 20:
        result["confidence"] = min(1.0, 0.7 + (result["table_rows_count"] / 100) * 0.3)
    elif result["table_rows_count"] > 10:
        result["confidence"] = 0.6 + (result["table_rows_count"] / 20) * 0.1
    elif result["table_rows_count"] > 5:
        result["confidence"] = 0.5 + (result["table_rows_count"] / 10) * 0.1
    elif result["table_ratio"] > 0.2:
        result["confidence"] = 0.6
    elif result["table_ratio"] > 0.15:
        result["confidence"] = 0.5
    
    return result


def _detect_table_blocks(lines: List[str]) -> List[Dict[str, Any]]:
    """
    检测连续的表格块
    
    Args:
        lines: 文件行列表
    
    Returns:
        表格块列表，每个块包含起始行、结束行、行数等信息
    """
    table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
    table_marker_pattern = re.compile(r'^[\+\-\|=\s]+$')
    
    blocks = []
    current_block_start = None
    current_block_lines = []
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        is_table_row = table_row_pattern.match(stripped)
        is_table_marker = table_marker_pattern.match(stripped)
        
        if is_table_row or is_table_marker:
            if current_block_start is None:
                current_block_start = i
            current_block_lines.append(i)
        else:
            if current_block_start is not None and len(current_block_lines) >= 3:
                # 保存当前块
                blocks.append({
                    "start_line": current_block_start,
                    "end_line": i - 1,
                    "line_count": len(current_block_lines),
                    "row_count": sum(1 for idx in current_block_lines if table_row_pattern.match(lines[idx].strip())),
                })
            current_block_start = None
            current_block_lines = []
    
    # 处理最后一个块
    if current_block_start is not None and len(current_block_lines) >= 3:
        blocks.append({
            "start_line": current_block_start,
            "end_line": len(lines) - 1,
            "line_count": len(current_block_lines),
            "row_count": sum(1 for idx in current_block_lines if table_row_pattern.match(lines[idx].strip())),
        })
    
    return blocks


def parse_table_structure(file_path: str, start_line: int = 0, end_line: Optional[int] = None) -> Dict[str, Any]:
    """
    解析表格结构（使用pandas等工具）
    
    Args:
        file_path: 文件路径
        start_line: 起始行号
        end_line: 结束行号（None表示到文件末尾）
    
    Returns:
        表格结构信息，包含：
        - headers: 表头列表
        - rows: 数据行列表
        - column_count: 列数
        - has_header: 是否有表头
    """
    result = {
        "headers": [],
        "rows": [],
        "column_count": 0,
        "has_header": False,
    }
    
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            all_lines = f.readlines()
        
        if end_line is None:
            end_line = len(all_lines)
        
        lines = [line.rstrip("\n\r") for line in all_lines[start_line:end_line]]
        
        # 提取表格行（| ... | ... |）
        table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
        table_lines = [line.strip() for line in lines if table_row_pattern.match(line.strip())]
        
        if not table_lines:
            return result
        
        # 解析第一行作为表头（如果看起来像表头）
        first_line = table_lines[0]
        columns = [col.strip() for col in first_line.split("|")[1:-1]]  # 去掉首尾空元素
        
        # 判断第一行是否是表头（包含字母、不是纯数字）
        has_letters = any(any(c.isalpha() for c in col) for col in columns)
        is_numeric = all(col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == "" for col in columns)
        
        if has_letters and not is_numeric:
            result["headers"] = columns
            result["has_header"] = True
            data_lines = table_lines[1:]
        else:
            # 第一行也是数据行
            result["headers"] = [f"column_{i+1}" for i in range(len(columns))]
            result["has_header"] = False
            data_lines = table_lines
        
        # 解析数据行
        for line in data_lines:
            columns = [col.strip() for col in line.split("|")[1:-1]]
            if columns:  # 确保不是空行
                result["rows"].append(columns)
        
        result["column_count"] = len(result["headers"]) if result["headers"] else (len(result["rows"][0]) if result["rows"] else 0)
        
    except Exception as e:
        pass
    
    return result


def detect_key_value_format(file_path: str, sample_lines: Optional[int] = 200) -> Dict[str, Any]:
    """
    检测文件中是否包含键值对格式
    
    Args:
        file_path: 文件路径
        sample_lines: 采样行数
    
    Returns:
        检测结果字典
    """
    result = {
        "has_key_value": False,
        "kv_pairs_count": 0,
        "kv_ratio": 0.0,
        "confidence": 0.0,
    }
    
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            lines = [line.rstrip("\n\r") for line in f.readlines()[:sample_lines]]
    except Exception:
        return result
    
    non_empty_lines = [line for line in lines if line.strip()]
    if not non_empty_lines:
        return result
    
    # 键值对模式：key: value 或 key=value
    kv_pattern1 = re.compile(r'^[^\s:]+[:\s]+[:\s]+.*$')  # key: value
    kv_pattern2 = re.compile(r'^[^\s=]+\s*=\s*.+$')  # key=value
    
    kv_lines = []
    for line in non_empty_lines:
        stripped = line.strip()
        # 排除表格行
        if not re.match(r'^\s*\|.*\|.*\|', stripped):
            if kv_pattern1.match(stripped) or kv_pattern2.match(stripped):
                kv_lines.append(line)
    
    result["kv_pairs_count"] = len(kv_lines)
    result["kv_ratio"] = len(kv_lines) / len(non_empty_lines) if non_empty_lines else 0.0
    
    # 判断是否包含键值对格式
    if result["kv_pairs_count"] > 5 or result["kv_ratio"] > 0.3:
        result["has_key_value"] = True
    
    # 计算置信度
    if result["kv_pairs_count"] > 20:
        result["confidence"] = min(1.0, 0.7 + (result["kv_pairs_count"] / 100) * 0.3)
    elif result["kv_pairs_count"] > 10:
        result["confidence"] = 0.6 + (result["kv_pairs_count"] / 20) * 0.1
    elif result["kv_ratio"] > 0.4:
        result["confidence"] = 0.7
    elif result["kv_ratio"] > 0.3:
        result["confidence"] = 0.6
    
    return result


def classify_file_format(file_path: str) -> Tuple[str, float]:
    """
    分类文件格式（使用工具检测，不依赖LLM）
    
    Args:
        file_path: 文件路径
    
    Returns:
        (格式类型, 置信度) 元组
        格式类型: "tabular", "key_value", "description", "mixed", "unknown"
    """
    # 检测表格格式
    table_result = detect_table_format(file_path)
    
    # 检测键值对格式
    kv_result = detect_key_value_format(file_path)
    
    # 判断格式
    if table_result["has_table"] and table_result["confidence"] > kv_result["confidence"]:
        return ("tabular", table_result["confidence"])
    elif kv_result["has_key_value"] and kv_result["confidence"] > table_result["confidence"]:
        return ("key_value", kv_result["confidence"])
    elif table_result["has_table"] and kv_result["has_key_value"]:
        # 混合格式
        return ("mixed", (table_result["confidence"] + kv_result["confidence"]) / 2)
    elif table_result["has_table"]:
        return ("tabular", table_result["confidence"])
    elif kv_result["has_key_value"]:
        return ("key_value", kv_result["confidence"])
    else:
        return ("description", 0.5)  # 默认描述性文本

