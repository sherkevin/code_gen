"""
模式检测工具：识别数据模式（键值对、表格数据、层次结构）
"""
import re
from typing import Dict, List, Any, Optional


def detect_pattern_type(lines: List[str]) -> str:
    """
    检测主要的模式类型
    
    Returns:
        "key_value", "tabular", "hierarchical", "mixed", "unknown"
    """
    key_value_count = 0
    tabular_count = 0
    hierarchical_count = 0
    
    for line in lines[:50]:
        line = line.strip()
        if not line or line.startswith(("+", "-", "=", "#")):
            continue
        
        # 检测键值对（优先检测）- 检查是否有 key:value 或 key=value 模式
        # 如果一行中包含多个键值对模式，优先认为是键值对模式
        kv_matches = len(re.findall(r"[A-Za-z_][A-Za-z0-9_]*\s*[:=]\s*", line))
        if kv_matches > 0:
            key_value_count += 1
            # 如果一行中有多个键值对，权重更高
            if kv_matches >= 2:
                key_value_count += 0.5
        
        # 检测表格（包含多个分隔符，但排除键值对的冒号）
        # 只有在没有键值对特征的情况下才考虑表格模式
        if kv_matches == 0:
            # 检测多个相同的分隔符（如制表符、逗号等）
            separators = ["\t", "|", ",", ";", "  "]  # 多个空格
            for sep in separators:
                parts = line.split(sep)
                if len(parts) >= 3:  # 至少3列才认为是表格
                    # 检查是否所有部分都有内容且长度相似（表格特征）
                    if all(len(p.strip()) > 0 for p in parts[:3]) and all(len(p.strip()) < 100 for p in parts[:3]):
                        tabular_count += 1
                        break
        
        # 检测层次结构（缩进）
        if line.startswith((" ", "\t")) and not line.strip().startswith(("+", "-", "=")):
            hierarchical_count += 1
    
    total = len([l for l in lines[:50] if l.strip() and not l.strip().startswith(("+", "-", "="))])
    if total == 0:
        return "unknown"
    
    kv_ratio = key_value_count / total
    tab_ratio = tabular_count / total
    hier_ratio = hierarchical_count / total
    
    # 确定主要模式（键值对优先级最高）
    if kv_ratio > 0.3:  # 降低阈值，只要有30%的键值对特征就认为是指键值对
        return "key_value"
    elif tab_ratio > 0.5:
        return "tabular"
    elif hier_ratio > 0.3:
        return "hierarchical"
    elif kv_ratio > 0.1 or tab_ratio > 0.2 or hier_ratio > 0.2:
        return "mixed"
    else:
        return "unknown"


def extract_key_value_pairs(lines: List[str]) -> List[Dict[str, str]]:
    """提取键值对"""
    pairs = []
    patterns = [
        re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*[:=]\s*(.+)$"),  # key: value 或 key=value
        re.compile(r"^([A-Za-z_][A-Za-z0-9_\s]+?)\s{2,}(.+)$"),   # key    value (多个空格)
    ]
    
    for line in lines:
        line = line.strip()
        if not line or line.startswith(("+", "-", "=", "#")):
            continue
        
        for pattern in patterns:
            match = pattern.match(line)
            if match:
                key = match.group(1).strip()
                value = match.group(2).strip()
                pairs.append({"key": key, "value": value})
                break
    
    return pairs


def extract_tabular_structure(lines: List[str]) -> Optional[Dict[str, Any]]:
    """提取表格结构"""
    if not lines:
        return None
    
    # 找到第一个非空、非分隔线的行作为表头参考
    header_line = None
    data_lines = []
    
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        if header_line is None:
            header_line = stripped
        else:
            data_lines.append(stripped)
    
    if not header_line:
        return None
    
    # 尝试不同分隔符
    delimiters = ["\t", "|", ",", ";", "  "]  # 多个空格也算
    
    for delim in delimiters:
        if delim in header_line:
            header_cols = [col.strip() for col in header_line.split(delim) if col.strip()]
            if len(header_cols) >= 2:
                return {
                    "delimiter": delim,
                    "header": header_cols,
                    "sample_rows": [
                        [col.strip() for col in line.split(delim) if col.strip()]
                        for line in data_lines[:5]
                    ],
                }
    
    return None


def extract_hierarchical_structure(lines: List[str]) -> List[Dict[str, Any]]:
    """提取层次结构"""
    structure = []
    stack = []
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=")):
            continue
        
        indent = len(line) - len(line.lstrip())
        level = indent // 2  # 假设每2个空格为一个层级
        
        # 清理栈，移除更深层级
        while stack and stack[-1]["level"] >= level:
            stack.pop()
        
        item = {
            "level": level,
            "content": stripped,
            "line": i,
        }
        
        if stack:
            item["parent"] = stack[-1]["content"][:30]
        
        structure.append(item)
        stack.append(item)
    
    return structure[:20]  # 返回前20个条目


def analyze_sections(lines: List[str]) -> List[Dict[str, Any]]:
    """分析节段，识别节段分隔符和标题"""
    sections = []
    current_section = None
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        
        # 检测节段分隔符（如 "-------------------- Izkp Ahtpm Tlbnshvmni --------------------"）
        # 分隔符通常包含多个 - 或 =，中间可能包含文字（节段标题）
        if len(stripped) > 10:
            # 检查是否主要是分隔符字符（-、=、+）
            separator_chars = sum(1 for c in stripped if c in "-=+")
            if separator_chars >= len(stripped) * 0.5:  # 至少50%是分隔符字符
                # 尝试提取节段标题（分隔符中间的文字）
                # 模式：多个分隔符 + 文字 + 多个分隔符
                title_match = re.search(r"[-=+]{3,}\s*([^-=+]+?)\s*[-=+]{3,}", stripped)
                if title_match:
                    section_title = title_match.group(1).strip()
                    # 保存当前节段（如果有）
                    if current_section:
                        sections.append(current_section)
                    # 创建新节段
                    current_section = {
                        "separator_line": i,
                        "title": section_title,
                        "separator": stripped,
                        "content": [],
                    }
                elif current_section is None:
                    # 纯分隔符行，可能是节段开始但没有标题
                    current_section = {
                        "separator_line": i,
                        "title": None,
                        "separator": stripped,
                        "content": [],
                    }
                continue
        
        # 如果当前有节段，添加内容
        if current_section is not None:
            if stripped and not stripped.startswith(("+", "-", "=")):
                current_section["content"].append(stripped)
        else:
            # 检测可能的节段标题（全大写、特殊格式等）
            if stripped and stripped.isupper() and len(stripped) < 50:
                sections.append({
                    "separator_line": i,
                    "title": stripped,
                    "separator": None,
                    "content": [],
                })
    
    if current_section:
        sections.append(current_section)
    
    return sections


def extract_section_title(separator_line: str) -> Optional[str]:
    """
    从节段分隔符行中提取标题
    
    Args:
        separator_line: 分隔符行（如 "-------------------- Section Title --------------------"）
        
    Returns:
        提取的标题，如果没有标题则返回 None
    """
    if not separator_line or len(separator_line) <= 10:
        return None
    
    # 检查是否主要是分隔符字符
    separator_chars = sum(1 for c in separator_line if c in "-=+")
    if separator_chars < len(separator_line) * 0.5:
        return None
    
    # 尝试提取节段标题（分隔符中间的文字）
    title_match = re.search(r"[-=+]{3,}\s*([^-=+]+?)\s*[-=+]{3,}", separator_line)
    if title_match:
        title = title_match.group(1).strip()
        return title if title else None
    
    return None

