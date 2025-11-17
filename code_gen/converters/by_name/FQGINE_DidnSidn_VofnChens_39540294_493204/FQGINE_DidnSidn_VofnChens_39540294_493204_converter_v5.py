"""
日志文件转 JSON 转换器（合并脚本）
自动生成：基于块拆分和合并
"""
from typing import Dict, Any, List
import re

# ========== 公共函数 ==========
# 无公共函数

# ========== 块处理函数 ==========

# KeyValues 块处理函数
def process_keyvalues_block_1(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 1
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_3(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 3
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_5(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 5
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_7(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 7
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_9(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 9
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_31(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 31
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_34(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 34
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_38(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 38
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_41(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 41
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_65(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 65
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_68(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 68
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_72(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 72
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_75(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 75
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_79(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 79
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_84(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 84
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_88(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 88
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_92(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 92
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_94(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 94
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_98(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 98
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_101(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 101
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_106(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 106
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_108(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 108
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_112(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 112
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_116(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 116
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_118(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 118
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_122(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 122
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_125(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 125
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_130(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 130
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_132(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 132
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_136(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 136
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_140(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 140
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_142(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 142
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_146(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 146
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_149(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 149
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_154(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 154
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_156(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 156
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_160(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 160
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_164(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 164
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_166(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 166
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result

def process_keyvalues_block_170(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 KeyValues 块 170
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {
        "blockType": "KeyValues",
        "title": None,
        "data": {},
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\s]+?)\s*[:=]\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result


# DescriptiveText 块处理函数
def process_descriptivetext_block_2(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 2
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_4(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 4
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_6(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 6
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_8(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 8
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_10(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 10
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_20(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 20
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_30(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 30
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_37(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 37
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_44(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 44
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_54(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 54
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_64(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 64
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_71(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 71
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_78(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 78
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_83(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 83
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_87(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 87
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_91(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 91
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_93(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 93
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_97(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 97
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_105(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 105
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_107(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 107
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_111(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 111
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_115(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 115
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_117(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 117
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_121(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 121
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_129(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 129
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_131(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 131
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_135(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 135
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_139(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 139
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_141(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 141
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_145(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 145
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_153(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 153
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_155(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 155
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_159(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 159
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_163(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 163
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_165(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 165
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_169(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 169
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

def process_descriptivetext_block_173(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块 173
    
    Args:
        lines: 文件所有行
        start_line: 起始行号（1-based）
        end_line: 结束行号（1-based）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 提取块内容
    block_lines = lines[start_line - 1:end_line]  # 转换为0-based索引
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result


# Table 块处理函数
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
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
    table_separator_pattern = re.compile(r'^[\+\-\|=\s]+$')  # 表格分隔线（+---+ 或 |===|）
    table_rows = []
    separator_positions = []
    
    for i, line in enumerate(block_lines):
        stripped = line.strip()
        if table_separator_pattern.match(stripped):
            # 记录分隔线位置
            separator_positions.append(i)
        elif table_row_pattern.match(stripped):
            # 解析列
            columns = [col.strip() for col in stripped.split("|")[1:-1]]  # 去掉首尾空元素
            if columns:
                table_rows.append((i, columns))  # 保存行号和列数据
    
    if table_rows:
        # 智能识别表头
        # 规则：分隔线（+===+ 或 +---+）之前的所有表格行都是表头，之后的是数据行
        header_rows = []
        data_start_idx = 0
        
        if separator_positions:
            # 找到最后一个分隔线（通常是表头和数据行的分界）
            # 规则：分隔线之前的所有表格行都是表头，之后的是数据行
            last_separator_idx = separator_positions[-1]
            # 分隔线之前的所有表格行都是表头（即使之后没有数据行，也要识别表头）
            header_rows = [cols for idx, cols in table_rows if idx < last_separator_idx]
            # 分隔线之后的第一行开始是数据
            for i, (row_idx, columns) in enumerate(table_rows):
                if row_idx > last_separator_idx:
                    data_start_idx = i
                    break
            # 如果分隔线之后没有数据行，data_start_idx保持为len(table_rows)，表示所有行都是表头
            if data_start_idx == 0 and header_rows:
                # 有表头但没有数据行的情况
                data_start_idx = len(table_rows)
        else:
            # 没有分隔线，使用启发式方法识别表头
            # 规则：优先识别表头，避免使用默认列名
            # 比较前几行的特征，找到最可能的表头行
            if len(table_rows) >= 2:
                first_row = table_rows[0][1]
                second_row = table_rows[1][1]
                
                # 检查第一行是否更像表头
                first_has_letters = any(any(c.isalpha() for c in col) for col in first_row)
                first_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in first_row
                )
                second_is_numeric = all(
                    col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                    for col in second_row
                )
                
                # 如果第一行有字母且不是纯数字，第二行是数字，则第一行是表头
                if first_has_letters and not first_is_numeric and second_is_numeric:
                    header_rows = [first_row]
                    data_start_idx = 1
                else:
                    # 检查前两行是否都是表头（多行表头）
                    second_has_letters = any(any(c.isalpha() for c in col) for col in second_row)
                    both_have_letters = first_has_letters and second_has_letters
                    if both_have_letters and not first_is_numeric and not second_is_numeric:
                        # 可能是多行表头，合并它们
                        header_rows = [first_row, second_row]
                        data_start_idx = 2
                    elif first_has_letters and not first_is_numeric:
                        # 第一行有字母，即使第二行也有字母，也优先使用第一行作为表头
                        header_rows = [first_row]
                        data_start_idx = 1
                    elif len(table_rows) >= 3:
                        # 检查第三行是否是数据行
                        third_row = table_rows[2][1]
                        third_is_numeric = all(
                            col.replace(".", "").replace("-", "").replace(" ", "").isdigit() or col == ""
                            for col in third_row
                        )
                        # 如果前两行都有字母，第三行是数字，则前两行是表头
                        if both_have_letters and third_is_numeric:
                            header_rows = [first_row, second_row]
                            data_start_idx = 2
                        elif first_has_letters:
                            # 至少第一行有字母，使用第一行作为表头
                            header_rows = [first_row]
                            data_start_idx = 1
                        else:
                            # 即使没有字母，也使用第一行作为表头（避免column_i）
                            header_rows = [first_row]
                            data_start_idx = 1
                    else:
                        # 至少使用第一行作为表头（避免column_i）
                        header_rows = [first_row]
                        data_start_idx = 1
            else:
                # 只有一行，使用它作为表头（避免column_i）
                first_row = table_rows[0][1]
                header_rows = [first_row]
                data_start_idx = 1  # 如果只有一行，它既是表头也是数据（空表格）
        
        # 合并多行表头（用空格连接）
        # 确保始终有表头，避免使用默认列名
        if header_rows:
            if len(header_rows) == 1:
                # 单行表头：清理空列，但保留非空列名
                cleaned_headers = []
                for i, h in enumerate(header_rows[0]):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else header_rows[0]
            else:
                # 多行表头：合并相同位置的列
                max_cols = max(len(row) for row in header_rows)
                merged_headers = []
                for i in range(max_cols):
                    header_parts = []
                    for row in header_rows:
                        if i < len(row) and row[i] and row[i].strip():
                            header_parts.append(row[i].strip())
                    merged_header = " ".join(header_parts).strip()
                    if merged_header:
                        merged_headers.append(merged_header)
                    else:
                        # 空列使用列位置命名（但避免column_i格式）
                        merged_headers.append(f"Col{i+1}")
                result["headers"] = merged_headers if merged_headers else [f"Col{i+1}" for i in range(max_cols)]
        else:
            # 如果没有识别到表头（不应该发生），至少使用第一行作为表头
            if table_rows:
                first_row = table_rows[0][1]
                cleaned_headers = []
                for i, h in enumerate(first_row):
                    cleaned = h.strip() if h else ""
                    if cleaned:
                        cleaned_headers.append(cleaned)
                    else:
                        cleaned_headers.append(f"Col{i+1}")
                result["headers"] = cleaned_headers if cleaned_headers else [f"Col{i+1}" for i in range(len(first_row))]
            else:
                # 完全没有表格行（不应该发生）
                result["headers"] = []
        
        # 提取数据行
        data_rows = [cols for idx, cols in table_rows[data_start_idx:]]
        result["rows"] = []
        for row in data_rows:
            row_dict = {}
            for i, col in enumerate(row):
                if i < len(result["headers"]):
                    header = result["headers"][i]
                else:
                    # 如果列数超过表头，使用Col格式（避免column_i）
                    header = f"Col{i+1}"
                row_dict[header] = col.strip() if col else ""
            # 如果列数少于表头，补充空值
            for i in range(len(row), len(result["headers"])):
                row_dict[result["headers"][i]] = ""
            result["rows"].append(row_dict)
    
    return result

def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON
    根据块配置处理不同格式的块
    
    Args:
        input_path: 输入文件路径
        output_path: 输出 JSON 文件路径
    """
    import json
    import logging
    from pathlib import Path
    
    # 读取文件所有行
    with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
        all_lines = [line.rstrip("\n\r") for line in f.readlines()]
    
    # 初始化结果结构（符合templates/common/output.json格式）
    result = {
        "fileName": Path(input_path).name,
        "header": None,
        "sections": [],
    }
    
    # 块配置（按id排序）
    blocks_config = [
    {
        "id": 1,
        "start_line": 1,
        "end_line": 3,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_1"
    },
    {
        "id": 2,
        "start_line": 4,
        "end_line": 5,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_2"
    },
    {
        "id": 3,
        "start_line": 7,
        "end_line": 14,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_3"
    },
    {
        "id": 4,
        "start_line": 15,
        "end_line": 15,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_4"
    },
    {
        "id": 5,
        "start_line": 16,
        "end_line": 20,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_5"
    },
    {
        "id": 6,
        "start_line": 21,
        "end_line": 21,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_6"
    },
    {
        "id": 7,
        "start_line": 22,
        "end_line": 22,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_7"
    },
    {
        "id": 8,
        "start_line": 23,
        "end_line": 23,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_8"
    },
    {
        "id": 9,
        "start_line": 24,
        "end_line": 28,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_9"
    },
    {
        "id": 10,
        "start_line": 29,
        "end_line": 31,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_10"
    },
    {
        "id": 11,
        "start_line": 33,
        "end_line": 33,
        "block_type": "Table",
        "handler_func": "process_table_block_11"
    },
    {
        "id": 12,
        "start_line": 35,
        "end_line": 36,
        "block_type": "Table",
        "handler_func": "process_table_block_12"
    },
    {
        "id": 13,
        "start_line": 38,
        "end_line": 391,
        "block_type": "Table",
        "handler_func": "process_table_block_13"
    },
    {
        "id": 14,
        "start_line": 394,
        "end_line": 394,
        "block_type": "Table",
        "handler_func": "process_table_block_14"
    },
    {
        "id": 15,
        "start_line": 396,
        "end_line": 397,
        "block_type": "Table",
        "handler_func": "process_table_block_15"
    },
    {
        "id": 16,
        "start_line": 399,
        "end_line": 752,
        "block_type": "Table",
        "handler_func": "process_table_block_16"
    },
    {
        "id": 17,
        "start_line": 755,
        "end_line": 755,
        "block_type": "Table",
        "handler_func": "process_table_block_17"
    },
    {
        "id": 18,
        "start_line": 757,
        "end_line": 758,
        "block_type": "Table",
        "handler_func": "process_table_block_18"
    },
    {
        "id": 19,
        "start_line": 760,
        "end_line": 1113,
        "block_type": "Table",
        "handler_func": "process_table_block_19"
    },
    {
        "id": 20,
        "start_line": 1115,
        "end_line": 1121,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_20"
    },
    {
        "id": 21,
        "start_line": 1123,
        "end_line": 1123,
        "block_type": "Table",
        "handler_func": "process_table_block_21"
    },
    {
        "id": 22,
        "start_line": 1125,
        "end_line": 1126,
        "block_type": "Table",
        "handler_func": "process_table_block_22"
    },
    {
        "id": 23,
        "start_line": 1128,
        "end_line": 1479,
        "block_type": "Table",
        "handler_func": "process_table_block_23"
    },
    {
        "id": 24,
        "start_line": 1482,
        "end_line": 1482,
        "block_type": "Table",
        "handler_func": "process_table_block_24"
    },
    {
        "id": 25,
        "start_line": 1484,
        "end_line": 1485,
        "block_type": "Table",
        "handler_func": "process_table_block_25"
    },
    {
        "id": 26,
        "start_line": 1487,
        "end_line": 1838,
        "block_type": "Table",
        "handler_func": "process_table_block_26"
    },
    {
        "id": 27,
        "start_line": 1841,
        "end_line": 1841,
        "block_type": "Table",
        "handler_func": "process_table_block_27"
    },
    {
        "id": 28,
        "start_line": 1843,
        "end_line": 1844,
        "block_type": "Table",
        "handler_func": "process_table_block_28"
    },
    {
        "id": 29,
        "start_line": 1846,
        "end_line": 2197,
        "block_type": "Table",
        "handler_func": "process_table_block_29"
    },
    {
        "id": 30,
        "start_line": 2199,
        "end_line": 2205,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_30"
    },
    {
        "id": 31,
        "start_line": 2207,
        "end_line": 2207,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_31"
    },
    {
        "id": 32,
        "start_line": 2209,
        "end_line": 2210,
        "block_type": "Table",
        "handler_func": "process_table_block_32"
    },
    {
        "id": 33,
        "start_line": 2212,
        "end_line": 2544,
        "block_type": "Table",
        "handler_func": "process_table_block_33"
    },
    {
        "id": 34,
        "start_line": 2547,
        "end_line": 2547,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_34"
    },
    {
        "id": 35,
        "start_line": 2549,
        "end_line": 2550,
        "block_type": "Table",
        "handler_func": "process_table_block_35"
    },
    {
        "id": 36,
        "start_line": 2552,
        "end_line": 2884,
        "block_type": "Table",
        "handler_func": "process_table_block_36"
    },
    {
        "id": 37,
        "start_line": 2886,
        "end_line": 2892,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_37"
    },
    {
        "id": 38,
        "start_line": 2894,
        "end_line": 2894,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_38"
    },
    {
        "id": 39,
        "start_line": 2896,
        "end_line": 2897,
        "block_type": "Table",
        "handler_func": "process_table_block_39"
    },
    {
        "id": 40,
        "start_line": 2899,
        "end_line": 3246,
        "block_type": "Table",
        "handler_func": "process_table_block_40"
    },
    {
        "id": 41,
        "start_line": 3249,
        "end_line": 3249,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_41"
    },
    {
        "id": 42,
        "start_line": 3251,
        "end_line": 3252,
        "block_type": "Table",
        "handler_func": "process_table_block_42"
    },
    {
        "id": 43,
        "start_line": 3254,
        "end_line": 3601,
        "block_type": "Table",
        "handler_func": "process_table_block_43"
    },
    {
        "id": 44,
        "start_line": 3603,
        "end_line": 3609,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_44"
    },
    {
        "id": 45,
        "start_line": 3611,
        "end_line": 3611,
        "block_type": "Table",
        "handler_func": "process_table_block_45"
    },
    {
        "id": 46,
        "start_line": 3613,
        "end_line": 3614,
        "block_type": "Table",
        "handler_func": "process_table_block_46"
    },
    {
        "id": 47,
        "start_line": 3616,
        "end_line": 3969,
        "block_type": "Table",
        "handler_func": "process_table_block_47"
    },
    {
        "id": 48,
        "start_line": 3972,
        "end_line": 3972,
        "block_type": "Table",
        "handler_func": "process_table_block_48"
    },
    {
        "id": 49,
        "start_line": 3974,
        "end_line": 3975,
        "block_type": "Table",
        "handler_func": "process_table_block_49"
    },
    {
        "id": 50,
        "start_line": 3977,
        "end_line": 4330,
        "block_type": "Table",
        "handler_func": "process_table_block_50"
    },
    {
        "id": 51,
        "start_line": 4333,
        "end_line": 4333,
        "block_type": "Table",
        "handler_func": "process_table_block_51"
    },
    {
        "id": 52,
        "start_line": 4335,
        "end_line": 4336,
        "block_type": "Table",
        "handler_func": "process_table_block_52"
    },
    {
        "id": 53,
        "start_line": 4338,
        "end_line": 4691,
        "block_type": "Table",
        "handler_func": "process_table_block_53"
    },
    {
        "id": 54,
        "start_line": 4693,
        "end_line": 4699,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_54"
    },
    {
        "id": 55,
        "start_line": 4701,
        "end_line": 4701,
        "block_type": "Table",
        "handler_func": "process_table_block_55"
    },
    {
        "id": 56,
        "start_line": 4703,
        "end_line": 4704,
        "block_type": "Table",
        "handler_func": "process_table_block_56"
    },
    {
        "id": 57,
        "start_line": 4706,
        "end_line": 5060,
        "block_type": "Table",
        "handler_func": "process_table_block_57"
    },
    {
        "id": 58,
        "start_line": 5063,
        "end_line": 5063,
        "block_type": "Table",
        "handler_func": "process_table_block_58"
    },
    {
        "id": 59,
        "start_line": 5065,
        "end_line": 5066,
        "block_type": "Table",
        "handler_func": "process_table_block_59"
    },
    {
        "id": 60,
        "start_line": 5068,
        "end_line": 5422,
        "block_type": "Table",
        "handler_func": "process_table_block_60"
    },
    {
        "id": 61,
        "start_line": 5425,
        "end_line": 5425,
        "block_type": "Table",
        "handler_func": "process_table_block_61"
    },
    {
        "id": 62,
        "start_line": 5427,
        "end_line": 5428,
        "block_type": "Table",
        "handler_func": "process_table_block_62"
    },
    {
        "id": 63,
        "start_line": 5430,
        "end_line": 5784,
        "block_type": "Table",
        "handler_func": "process_table_block_63"
    },
    {
        "id": 64,
        "start_line": 5786,
        "end_line": 5792,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_64"
    },
    {
        "id": 65,
        "start_line": 5794,
        "end_line": 5794,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_65"
    },
    {
        "id": 66,
        "start_line": 5796,
        "end_line": 5797,
        "block_type": "Table",
        "handler_func": "process_table_block_66"
    },
    {
        "id": 67,
        "start_line": 5799,
        "end_line": 6131,
        "block_type": "Table",
        "handler_func": "process_table_block_67"
    },
    {
        "id": 68,
        "start_line": 6134,
        "end_line": 6134,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_68"
    },
    {
        "id": 69,
        "start_line": 6136,
        "end_line": 6137,
        "block_type": "Table",
        "handler_func": "process_table_block_69"
    },
    {
        "id": 70,
        "start_line": 6139,
        "end_line": 6471,
        "block_type": "Table",
        "handler_func": "process_table_block_70"
    },
    {
        "id": 71,
        "start_line": 6473,
        "end_line": 6479,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_71"
    },
    {
        "id": 72,
        "start_line": 6481,
        "end_line": 6481,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_72"
    },
    {
        "id": 73,
        "start_line": 6483,
        "end_line": 6484,
        "block_type": "Table",
        "handler_func": "process_table_block_73"
    },
    {
        "id": 74,
        "start_line": 6486,
        "end_line": 6835,
        "block_type": "Table",
        "handler_func": "process_table_block_74"
    },
    {
        "id": 75,
        "start_line": 6838,
        "end_line": 6838,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_75"
    },
    {
        "id": 76,
        "start_line": 6840,
        "end_line": 6841,
        "block_type": "Table",
        "handler_func": "process_table_block_76"
    },
    {
        "id": 77,
        "start_line": 6843,
        "end_line": 7192,
        "block_type": "Table",
        "handler_func": "process_table_block_77"
    },
    {
        "id": 78,
        "start_line": 7194,
        "end_line": 7199,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_78"
    },
    {
        "id": 79,
        "start_line": 7201,
        "end_line": 7201,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_79"
    },
    {
        "id": 80,
        "start_line": 7203,
        "end_line": 7203,
        "block_type": "Table",
        "handler_func": "process_table_block_80"
    },
    {
        "id": 81,
        "start_line": 7205,
        "end_line": 7205,
        "block_type": "Table",
        "handler_func": "process_table_block_81"
    },
    {
        "id": 82,
        "start_line": 7207,
        "end_line": 7208,
        "block_type": "Table",
        "handler_func": "process_table_block_82"
    },
    {
        "id": 83,
        "start_line": 7210,
        "end_line": 7210,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_83"
    },
    {
        "id": 84,
        "start_line": 7211,
        "end_line": 7212,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_84"
    },
    {
        "id": 85,
        "start_line": 7214,
        "end_line": 7214,
        "block_type": "Table",
        "handler_func": "process_table_block_85"
    },
    {
        "id": 86,
        "start_line": 7216,
        "end_line": 7218,
        "block_type": "Table",
        "handler_func": "process_table_block_86"
    },
    {
        "id": 87,
        "start_line": 7220,
        "end_line": 7220,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_87"
    },
    {
        "id": 88,
        "start_line": 7221,
        "end_line": 7221,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_88"
    },
    {
        "id": 89,
        "start_line": 7223,
        "end_line": 7223,
        "block_type": "Table",
        "handler_func": "process_table_block_89"
    },
    {
        "id": 90,
        "start_line": 7225,
        "end_line": 7228,
        "block_type": "Table",
        "handler_func": "process_table_block_90"
    },
    {
        "id": 91,
        "start_line": 7230,
        "end_line": 7230,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_91"
    },
    {
        "id": 92,
        "start_line": 7231,
        "end_line": 7231,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_92"
    },
    {
        "id": 93,
        "start_line": 7232,
        "end_line": 7232,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_93"
    },
    {
        "id": 94,
        "start_line": 7233,
        "end_line": 7233,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_94"
    },
    {
        "id": 95,
        "start_line": 7235,
        "end_line": 7235,
        "block_type": "Table",
        "handler_func": "process_table_block_95"
    },
    {
        "id": 96,
        "start_line": 7237,
        "end_line": 7239,
        "block_type": "Table",
        "handler_func": "process_table_block_96"
    },
    {
        "id": 97,
        "start_line": 7241,
        "end_line": 7241,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_97"
    },
    {
        "id": 98,
        "start_line": 7242,
        "end_line": 7242,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_98"
    },
    {
        "id": 99,
        "start_line": 7244,
        "end_line": 7244,
        "block_type": "Table",
        "handler_func": "process_table_block_99"
    },
    {
        "id": 100,
        "start_line": 7246,
        "end_line": 7249,
        "block_type": "Table",
        "handler_func": "process_table_block_100"
    },
    {
        "id": 101,
        "start_line": 7251,
        "end_line": 7251,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_101"
    },
    {
        "id": 102,
        "start_line": 7253,
        "end_line": 7253,
        "block_type": "Table",
        "handler_func": "process_table_block_102"
    },
    {
        "id": 103,
        "start_line": 7255,
        "end_line": 7255,
        "block_type": "Table",
        "handler_func": "process_table_block_103"
    },
    {
        "id": 104,
        "start_line": 7257,
        "end_line": 7258,
        "block_type": "Table",
        "handler_func": "process_table_block_104"
    },
    {
        "id": 105,
        "start_line": 7260,
        "end_line": 7260,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_105"
    },
    {
        "id": 106,
        "start_line": 7261,
        "end_line": 7261,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_106"
    },
    {
        "id": 107,
        "start_line": 7262,
        "end_line": 7262,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_107"
    },
    {
        "id": 108,
        "start_line": 7263,
        "end_line": 7263,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_108"
    },
    {
        "id": 109,
        "start_line": 7265,
        "end_line": 7265,
        "block_type": "Table",
        "handler_func": "process_table_block_109"
    },
    {
        "id": 110,
        "start_line": 7267,
        "end_line": 7269,
        "block_type": "Table",
        "handler_func": "process_table_block_110"
    },
    {
        "id": 111,
        "start_line": 7271,
        "end_line": 7271,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_111"
    },
    {
        "id": 112,
        "start_line": 7272,
        "end_line": 7272,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_112"
    },
    {
        "id": 113,
        "start_line": 7274,
        "end_line": 7274,
        "block_type": "Table",
        "handler_func": "process_table_block_113"
    },
    {
        "id": 114,
        "start_line": 7276,
        "end_line": 7279,
        "block_type": "Table",
        "handler_func": "process_table_block_114"
    },
    {
        "id": 115,
        "start_line": 7281,
        "end_line": 7281,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_115"
    },
    {
        "id": 116,
        "start_line": 7282,
        "end_line": 7282,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_116"
    },
    {
        "id": 117,
        "start_line": 7283,
        "end_line": 7283,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_117"
    },
    {
        "id": 118,
        "start_line": 7284,
        "end_line": 7284,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_118"
    },
    {
        "id": 119,
        "start_line": 7286,
        "end_line": 7286,
        "block_type": "Table",
        "handler_func": "process_table_block_119"
    },
    {
        "id": 120,
        "start_line": 7288,
        "end_line": 7290,
        "block_type": "Table",
        "handler_func": "process_table_block_120"
    },
    {
        "id": 121,
        "start_line": 7292,
        "end_line": 7292,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_121"
    },
    {
        "id": 122,
        "start_line": 7293,
        "end_line": 7293,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_122"
    },
    {
        "id": 123,
        "start_line": 7295,
        "end_line": 7295,
        "block_type": "Table",
        "handler_func": "process_table_block_123"
    },
    {
        "id": 124,
        "start_line": 7297,
        "end_line": 7300,
        "block_type": "Table",
        "handler_func": "process_table_block_124"
    },
    {
        "id": 125,
        "start_line": 7302,
        "end_line": 7302,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_125"
    },
    {
        "id": 126,
        "start_line": 7304,
        "end_line": 7304,
        "block_type": "Table",
        "handler_func": "process_table_block_126"
    },
    {
        "id": 127,
        "start_line": 7306,
        "end_line": 7306,
        "block_type": "Table",
        "handler_func": "process_table_block_127"
    },
    {
        "id": 128,
        "start_line": 7308,
        "end_line": 7309,
        "block_type": "Table",
        "handler_func": "process_table_block_128"
    },
    {
        "id": 129,
        "start_line": 7311,
        "end_line": 7311,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_129"
    },
    {
        "id": 130,
        "start_line": 7312,
        "end_line": 7312,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_130"
    },
    {
        "id": 131,
        "start_line": 7313,
        "end_line": 7313,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_131"
    },
    {
        "id": 132,
        "start_line": 7314,
        "end_line": 7314,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_132"
    },
    {
        "id": 133,
        "start_line": 7316,
        "end_line": 7316,
        "block_type": "Table",
        "handler_func": "process_table_block_133"
    },
    {
        "id": 134,
        "start_line": 7318,
        "end_line": 7320,
        "block_type": "Table",
        "handler_func": "process_table_block_134"
    },
    {
        "id": 135,
        "start_line": 7322,
        "end_line": 7322,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_135"
    },
    {
        "id": 136,
        "start_line": 7323,
        "end_line": 7323,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_136"
    },
    {
        "id": 137,
        "start_line": 7325,
        "end_line": 7325,
        "block_type": "Table",
        "handler_func": "process_table_block_137"
    },
    {
        "id": 138,
        "start_line": 7327,
        "end_line": 7330,
        "block_type": "Table",
        "handler_func": "process_table_block_138"
    },
    {
        "id": 139,
        "start_line": 7332,
        "end_line": 7332,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_139"
    },
    {
        "id": 140,
        "start_line": 7333,
        "end_line": 7333,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_140"
    },
    {
        "id": 141,
        "start_line": 7334,
        "end_line": 7334,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_141"
    },
    {
        "id": 142,
        "start_line": 7335,
        "end_line": 7335,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_142"
    },
    {
        "id": 143,
        "start_line": 7337,
        "end_line": 7337,
        "block_type": "Table",
        "handler_func": "process_table_block_143"
    },
    {
        "id": 144,
        "start_line": 7339,
        "end_line": 7341,
        "block_type": "Table",
        "handler_func": "process_table_block_144"
    },
    {
        "id": 145,
        "start_line": 7343,
        "end_line": 7343,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_145"
    },
    {
        "id": 146,
        "start_line": 7344,
        "end_line": 7344,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_146"
    },
    {
        "id": 147,
        "start_line": 7346,
        "end_line": 7346,
        "block_type": "Table",
        "handler_func": "process_table_block_147"
    },
    {
        "id": 148,
        "start_line": 7348,
        "end_line": 7351,
        "block_type": "Table",
        "handler_func": "process_table_block_148"
    },
    {
        "id": 149,
        "start_line": 7353,
        "end_line": 7353,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_149"
    },
    {
        "id": 150,
        "start_line": 7355,
        "end_line": 7355,
        "block_type": "Table",
        "handler_func": "process_table_block_150"
    },
    {
        "id": 151,
        "start_line": 7357,
        "end_line": 7357,
        "block_type": "Table",
        "handler_func": "process_table_block_151"
    },
    {
        "id": 152,
        "start_line": 7359,
        "end_line": 7360,
        "block_type": "Table",
        "handler_func": "process_table_block_152"
    },
    {
        "id": 153,
        "start_line": 7362,
        "end_line": 7362,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_153"
    },
    {
        "id": 154,
        "start_line": 7363,
        "end_line": 7363,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_154"
    },
    {
        "id": 155,
        "start_line": 7364,
        "end_line": 7364,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_155"
    },
    {
        "id": 156,
        "start_line": 7365,
        "end_line": 7365,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_156"
    },
    {
        "id": 157,
        "start_line": 7367,
        "end_line": 7367,
        "block_type": "Table",
        "handler_func": "process_table_block_157"
    },
    {
        "id": 158,
        "start_line": 7369,
        "end_line": 7371,
        "block_type": "Table",
        "handler_func": "process_table_block_158"
    },
    {
        "id": 159,
        "start_line": 7373,
        "end_line": 7373,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_159"
    },
    {
        "id": 160,
        "start_line": 7374,
        "end_line": 7374,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_160"
    },
    {
        "id": 161,
        "start_line": 7376,
        "end_line": 7376,
        "block_type": "Table",
        "handler_func": "process_table_block_161"
    },
    {
        "id": 162,
        "start_line": 7378,
        "end_line": 7381,
        "block_type": "Table",
        "handler_func": "process_table_block_162"
    },
    {
        "id": 163,
        "start_line": 7383,
        "end_line": 7383,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_163"
    },
    {
        "id": 164,
        "start_line": 7384,
        "end_line": 7384,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_164"
    },
    {
        "id": 165,
        "start_line": 7385,
        "end_line": 7385,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_165"
    },
    {
        "id": 166,
        "start_line": 7386,
        "end_line": 7386,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_166"
    },
    {
        "id": 167,
        "start_line": 7388,
        "end_line": 7388,
        "block_type": "Table",
        "handler_func": "process_table_block_167"
    },
    {
        "id": 168,
        "start_line": 7390,
        "end_line": 7392,
        "block_type": "Table",
        "handler_func": "process_table_block_168"
    },
    {
        "id": 169,
        "start_line": 7394,
        "end_line": 7394,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_169"
    },
    {
        "id": 170,
        "start_line": 7395,
        "end_line": 7395,
        "block_type": "KeyValues",
        "handler_func": "process_keyvalues_block_170"
    },
    {
        "id": 171,
        "start_line": 7397,
        "end_line": 7397,
        "block_type": "Table",
        "handler_func": "process_table_block_171"
    },
    {
        "id": 172,
        "start_line": 7399,
        "end_line": 7402,
        "block_type": "Table",
        "handler_func": "process_table_block_172"
    },
    {
        "id": 173,
        "start_line": 7404,
        "end_line": 7405,
        "block_type": "DescriptiveText",
        "handler_func": "process_descriptivetext_block_173"
    }
]
    
    # 块元信息
    blocks_meta = [
    {
        "id": 1,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": None,
            "section_id": 1
        }
    },
    {
        "id": 2,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": None,
            "section_id": 1
        }
    },
    {
        "id": 3,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": "Klnm Mncxfdogsf",
            "section_separator_line": 6,
            "section_id": 2
        }
    },
    {
        "id": 4,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": "Klnm Mncxfdogsf",
            "section_separator_line": 6,
            "section_id": 2
        }
    },
    {
        "id": 5,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": "Klnm Mncxfdogsf",
            "section_separator_line": 6,
            "section_id": 2
        }
    },
    {
        "id": 6,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": "Klnm Mncxfdogsf",
            "section_separator_line": 6,
            "section_id": 2
        }
    },
    {
        "id": 7,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": "Klnm Mncxfdogsf",
            "section_separator_line": 6,
            "section_id": 2
        }
    },
    {
        "id": 8,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": "Klnm Mncxfdogsf",
            "section_separator_line": 6,
            "section_id": 2
        }
    },
    {
        "id": 9,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": "Klnm Mncxfdogsf",
            "section_separator_line": 6,
            "section_id": 2
        }
    },
    {
        "id": 10,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": "Klnm Mncxfdogsf",
            "section_separator_line": 6,
            "section_id": 2
        }
    },
    {
        "id": 11,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 32,
            "section_id": 3
        }
    },
    {
        "id": 12,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 34,
            "section_id": 4
        }
    },
    {
        "id": 13,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 37,
            "section_id": 5
        }
    },
    {
        "id": 14,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 393,
            "section_id": 7
        }
    },
    {
        "id": 15,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 395,
            "section_id": 8
        }
    },
    {
        "id": 16,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 398,
            "section_id": 9
        }
    },
    {
        "id": 17,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 754,
            "section_id": 11
        }
    },
    {
        "id": 18,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 756,
            "section_id": 12
        }
    },
    {
        "id": 19,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 759,
            "section_id": 13
        }
    },
    {
        "id": 20,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 1114,
            "section_id": 14
        }
    },
    {
        "id": 21,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 1122,
            "section_id": 15
        }
    },
    {
        "id": 22,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 1124,
            "section_id": 16
        }
    },
    {
        "id": 23,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 1127,
            "section_id": 17
        }
    },
    {
        "id": 24,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 1481,
            "section_id": 19
        }
    },
    {
        "id": 25,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 1483,
            "section_id": 20
        }
    },
    {
        "id": 26,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 1486,
            "section_id": 21
        }
    },
    {
        "id": 27,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 1840,
            "section_id": 23
        }
    },
    {
        "id": 28,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 1842,
            "section_id": 24
        }
    },
    {
        "id": 29,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 1845,
            "section_id": 25
        }
    },
    {
        "id": 30,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 2198,
            "section_id": 26
        }
    },
    {
        "id": 31,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 2206,
            "section_id": 27
        }
    },
    {
        "id": 32,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 2208,
            "section_id": 28
        }
    },
    {
        "id": 33,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 2211,
            "section_id": 29
        }
    },
    {
        "id": 34,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 2546,
            "section_id": 31
        }
    },
    {
        "id": 35,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 2548,
            "section_id": 32
        }
    },
    {
        "id": 36,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 2551,
            "section_id": 33
        }
    },
    {
        "id": 37,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 2885,
            "section_id": 34
        }
    },
    {
        "id": 38,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 2893,
            "section_id": 35
        }
    },
    {
        "id": 39,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 2895,
            "section_id": 36
        }
    },
    {
        "id": 40,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 2898,
            "section_id": 37
        }
    },
    {
        "id": 41,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 3248,
            "section_id": 39
        }
    },
    {
        "id": 42,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 3250,
            "section_id": 40
        }
    },
    {
        "id": 43,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 3253,
            "section_id": 41
        }
    },
    {
        "id": 44,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 3602,
            "section_id": 42
        }
    },
    {
        "id": 45,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 3610,
            "section_id": 43
        }
    },
    {
        "id": 46,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 3612,
            "section_id": 44
        }
    },
    {
        "id": 47,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 3615,
            "section_id": 45
        }
    },
    {
        "id": 48,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 3971,
            "section_id": 47
        }
    },
    {
        "id": 49,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 3973,
            "section_id": 48
        }
    },
    {
        "id": 50,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 3976,
            "section_id": 49
        }
    },
    {
        "id": 51,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 4332,
            "section_id": 51
        }
    },
    {
        "id": 52,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 4334,
            "section_id": 52
        }
    },
    {
        "id": 53,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 4337,
            "section_id": 53
        }
    },
    {
        "id": 54,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 4692,
            "section_id": 54
        }
    },
    {
        "id": 55,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 4700,
            "section_id": 55
        }
    },
    {
        "id": 56,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 4702,
            "section_id": 56
        }
    },
    {
        "id": 57,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 4705,
            "section_id": 57
        }
    },
    {
        "id": 58,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 5062,
            "section_id": 59
        }
    },
    {
        "id": 59,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 5064,
            "section_id": 60
        }
    },
    {
        "id": 60,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 5067,
            "section_id": 61
        }
    },
    {
        "id": 61,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 5424,
            "section_id": 63
        }
    },
    {
        "id": 62,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 5426,
            "section_id": 64
        }
    },
    {
        "id": 63,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 5429,
            "section_id": 65
        }
    },
    {
        "id": 64,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 5785,
            "section_id": 66
        }
    },
    {
        "id": 65,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 5793,
            "section_id": 67
        }
    },
    {
        "id": 66,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 5795,
            "section_id": 68
        }
    },
    {
        "id": 67,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 5798,
            "section_id": 69
        }
    },
    {
        "id": 68,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 6133,
            "section_id": 71
        }
    },
    {
        "id": 69,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 6135,
            "section_id": 72
        }
    },
    {
        "id": 70,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 6138,
            "section_id": 73
        }
    },
    {
        "id": 71,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 6472,
            "section_id": 74
        }
    },
    {
        "id": 72,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 6480,
            "section_id": 75
        }
    },
    {
        "id": 73,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 6482,
            "section_id": 76
        }
    },
    {
        "id": 74,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 6485,
            "section_id": 77
        }
    },
    {
        "id": 75,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 6837,
            "section_id": 79
        }
    },
    {
        "id": 76,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 6839,
            "section_id": 80
        }
    },
    {
        "id": 77,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 6842,
            "section_id": 81
        }
    },
    {
        "id": 78,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7193,
            "section_id": 82
        }
    },
    {
        "id": 79,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": "Aqdjzg Kxsrvn",
            "section_separator_line": 7200,
            "section_id": 83
        }
    },
    {
        "id": 80,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7202,
            "section_id": 84
        }
    },
    {
        "id": 81,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7204,
            "section_id": 85
        }
    },
    {
        "id": 82,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7206,
            "section_id": 86
        }
    },
    {
        "id": 83,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7209,
            "section_id": 87
        }
    },
    {
        "id": 84,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7209,
            "section_id": 87
        }
    },
    {
        "id": 85,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7213,
            "section_id": 88
        }
    },
    {
        "id": 86,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7215,
            "section_id": 89
        }
    },
    {
        "id": 87,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7219,
            "section_id": 90
        }
    },
    {
        "id": 88,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7219,
            "section_id": 90
        }
    },
    {
        "id": 89,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7222,
            "section_id": 91
        }
    },
    {
        "id": 90,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7224,
            "section_id": 92
        }
    },
    {
        "id": 91,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7229,
            "section_id": 93
        }
    },
    {
        "id": 92,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7229,
            "section_id": 93
        }
    },
    {
        "id": 93,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7229,
            "section_id": 93
        }
    },
    {
        "id": 94,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7229,
            "section_id": 93
        }
    },
    {
        "id": 95,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7234,
            "section_id": 94
        }
    },
    {
        "id": 96,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7236,
            "section_id": 95
        }
    },
    {
        "id": 97,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7240,
            "section_id": 96
        }
    },
    {
        "id": 98,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7240,
            "section_id": 96
        }
    },
    {
        "id": 99,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7243,
            "section_id": 97
        }
    },
    {
        "id": 100,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7245,
            "section_id": 98
        }
    },
    {
        "id": 101,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7250,
            "section_id": 99
        }
    },
    {
        "id": 102,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7252,
            "section_id": 100
        }
    },
    {
        "id": 103,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7254,
            "section_id": 101
        }
    },
    {
        "id": 104,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7256,
            "section_id": 102
        }
    },
    {
        "id": 105,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7259,
            "section_id": 103
        }
    },
    {
        "id": 106,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7259,
            "section_id": 103
        }
    },
    {
        "id": 107,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7259,
            "section_id": 103
        }
    },
    {
        "id": 108,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7259,
            "section_id": 103
        }
    },
    {
        "id": 109,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7264,
            "section_id": 104
        }
    },
    {
        "id": 110,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7266,
            "section_id": 105
        }
    },
    {
        "id": 111,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7270,
            "section_id": 106
        }
    },
    {
        "id": 112,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7270,
            "section_id": 106
        }
    },
    {
        "id": 113,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7273,
            "section_id": 107
        }
    },
    {
        "id": 114,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7275,
            "section_id": 108
        }
    },
    {
        "id": 115,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7280,
            "section_id": 109
        }
    },
    {
        "id": 116,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7280,
            "section_id": 109
        }
    },
    {
        "id": 117,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7280,
            "section_id": 109
        }
    },
    {
        "id": 118,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7280,
            "section_id": 109
        }
    },
    {
        "id": 119,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7285,
            "section_id": 110
        }
    },
    {
        "id": 120,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7287,
            "section_id": 111
        }
    },
    {
        "id": 121,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7291,
            "section_id": 112
        }
    },
    {
        "id": 122,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7291,
            "section_id": 112
        }
    },
    {
        "id": 123,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7294,
            "section_id": 113
        }
    },
    {
        "id": 124,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7296,
            "section_id": 114
        }
    },
    {
        "id": 125,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7301,
            "section_id": 115
        }
    },
    {
        "id": 126,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7303,
            "section_id": 116
        }
    },
    {
        "id": 127,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7305,
            "section_id": 117
        }
    },
    {
        "id": 128,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7307,
            "section_id": 118
        }
    },
    {
        "id": 129,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7310,
            "section_id": 119
        }
    },
    {
        "id": 130,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7310,
            "section_id": 119
        }
    },
    {
        "id": 131,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7310,
            "section_id": 119
        }
    },
    {
        "id": 132,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7310,
            "section_id": 119
        }
    },
    {
        "id": 133,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7315,
            "section_id": 120
        }
    },
    {
        "id": 134,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7317,
            "section_id": 121
        }
    },
    {
        "id": 135,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7321,
            "section_id": 122
        }
    },
    {
        "id": 136,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7321,
            "section_id": 122
        }
    },
    {
        "id": 137,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7324,
            "section_id": 123
        }
    },
    {
        "id": 138,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7326,
            "section_id": 124
        }
    },
    {
        "id": 139,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7331,
            "section_id": 125
        }
    },
    {
        "id": 140,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7331,
            "section_id": 125
        }
    },
    {
        "id": 141,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7331,
            "section_id": 125
        }
    },
    {
        "id": 142,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7331,
            "section_id": 125
        }
    },
    {
        "id": 143,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7336,
            "section_id": 126
        }
    },
    {
        "id": 144,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7338,
            "section_id": 127
        }
    },
    {
        "id": 145,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7342,
            "section_id": 128
        }
    },
    {
        "id": 146,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7342,
            "section_id": 128
        }
    },
    {
        "id": 147,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7345,
            "section_id": 129
        }
    },
    {
        "id": 148,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7347,
            "section_id": 130
        }
    },
    {
        "id": 149,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7352,
            "section_id": 131
        }
    },
    {
        "id": 150,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7354,
            "section_id": 132
        }
    },
    {
        "id": 151,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7356,
            "section_id": 133
        }
    },
    {
        "id": 152,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7358,
            "section_id": 134
        }
    },
    {
        "id": 153,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7361,
            "section_id": 135
        }
    },
    {
        "id": 154,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7361,
            "section_id": 135
        }
    },
    {
        "id": 155,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7361,
            "section_id": 135
        }
    },
    {
        "id": 156,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7361,
            "section_id": 135
        }
    },
    {
        "id": 157,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7366,
            "section_id": 136
        }
    },
    {
        "id": 158,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7368,
            "section_id": 137
        }
    },
    {
        "id": 159,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7372,
            "section_id": 138
        }
    },
    {
        "id": 160,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7372,
            "section_id": 138
        }
    },
    {
        "id": 161,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7375,
            "section_id": 139
        }
    },
    {
        "id": 162,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7377,
            "section_id": 140
        }
    },
    {
        "id": 163,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7382,
            "section_id": 141
        }
    },
    {
        "id": 164,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7382,
            "section_id": 141
        }
    },
    {
        "id": 165,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7382,
            "section_id": 141
        }
    },
    {
        "id": 166,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7382,
            "section_id": 141
        }
    },
    {
        "id": 167,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7387,
            "section_id": 142
        }
    },
    {
        "id": 168,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7389,
            "section_id": 143
        }
    },
    {
        "id": 169,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7393,
            "section_id": 144
        }
    },
    {
        "id": 170,
        "blockType": "KeyValues",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7393,
            "section_id": 144
        }
    },
    {
        "id": 171,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7396,
            "section_id": 145
        }
    },
    {
        "id": 172,
        "blockType": "Table",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7398,
            "section_id": 146
        }
    },
    {
        "id": 173,
        "blockType": "DescriptiveText",
        "section_metadata": {
            "section_title": None,
            "section_separator_line": 7403,
            "section_id": 147
        }
    }
]
    
    # 按块处理
    block_results = {}
    sections_map = {}  # section_id -> section数据
    
    for block_config in blocks_config:
        block_id = block_config["id"]
        start_line = block_config["start_line"]
        end_line = block_config["end_line"]
        block_type = block_config["block_type"]
        
        # 调用对应的处理函数
        try:
            block_result = None
            # 使用函数名直接调用（函数已在前面定义）
            handler_func_name = block_config["handler_func"]
            
            # 构建函数调用映射（在运行时使用）
            # 由于函数已在前面定义，可以直接通过名称调用
            handler_func = None
            try:
                # 尝试从locals获取
                handler_func = locals().get(handler_func_name)
                if handler_func is None:
                    # 尝试从globals获取
                    handler_func = globals().get(handler_func_name)
            except Exception:
                pass
            
            if handler_func and callable(handler_func):
                block_result = handler_func(all_lines, start_line, end_line)
            else:
                # 如果找不到函数，使用eval（函数名作为字符串）
                try:
                    handler_func = eval(handler_func_name)
                    block_result = handler_func(all_lines, start_line, end_line)
                except (NameError, TypeError) as e:
                    logging.warning(f"未找到处理函数 {handler_func_name}: {e}")
                    continue
            
            if block_result:
                block_result["id"] = block_id
                block_results[block_id] = block_result
                
                # 获取section信息
                block_meta = next((b for b in blocks_meta if b.get("id") == block_id), None)
                if block_meta:
                    section_meta = block_meta.get("section_metadata", {})
                    section_id = section_meta.get("section_id", 1)  # 默认section_id=1（文件开头）
                    
                    if section_id not in sections_map:
                        sections_map[section_id] = {
                            "id": section_id,  # section ID（全局唯一，从1开始递增）
                            "sectionTitle": section_meta.get("section_title") or "",
                            "blocks": [],
                        }
                    
                    sections_map[section_id]["blocks"].append(block_result)
        
        except Exception as e:
            logging.error(f"处理块 {block_id} 时出错: {e}")
            continue
    
    # 构建最终结果
    # 第一个KeyValues块作为header
    for block_id in sorted(block_results.keys()):
        block_result = block_results[block_id]
        if block_result.get("blockType") == "KeyValues" and result["header"] is None:
            result["header"] = {
                "blockType": "KeyValues",
                "title": "Report Header",
                "data": block_result.get("data", {}),
            }
            # 从sections中移除这个块
            for section in sections_map.values():
                section["blocks"] = [b for b in section["blocks"] if b.get("id") != block_id]
            break
    
    # 添加sections（按section_id排序，section_id从1开始）
    for section_id in sorted(sections_map.keys()):
        result["sections"].append(sections_map[section_id])
    
    # 输出到stdout和文件
    try:
        json_output = json.dumps(result, ensure_ascii=False, indent=2)
        print(json_output)
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        
        logging.info(f"成功转换到 {output_path}")
    except Exception as e:
        logging.error(f"写入 JSON 文件时出错: {e}")
        raise


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="将日志文件转换为 JSON 格式",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("input", help="输入日志文件路径")
    parser.add_argument("output", help="输出 JSON 文件路径")
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="启用详细输出",
    )
    
    args = parser.parse_args()
    
    if args.verbose:
        import logging
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        convert_to_json(args.input, args.output)
        print(f"转换完成: {args.input} -> {args.output}")
    except Exception as e:
        import logging
        logging.error(f"转换失败: {e}")
        import sys
        sys.exit(1)


if __name__ == "__main__":
    import logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    main()
