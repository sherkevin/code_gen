"""
KeyValues 块处理脚本
自动生成：处理 40 个 KeyValues 块
"""
from typing import Dict, Any, List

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

