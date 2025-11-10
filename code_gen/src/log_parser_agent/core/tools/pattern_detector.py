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
    """
    分析节段，识别分隔符中的节段标题
    
    支持格式：
    - `-------------------- Izkp Ahtpm Tlbnshvmni --------------------` (分隔符中包含标题)
    - `------------------------ Izkp  Wktwkmx ------------------------` (分隔符中包含标题)
    - 纯分隔符行（无标题）
    """
    sections = []
    current_section = None
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        
        # 检测节段分隔符（可能包含标题）
        # 格式：`-------------------- Title --------------------` 或 `------------------------ Title ------------------------`
        if len(stripped) > 0:
            # 检查是否是分隔符行（包含大量重复的 +、-、= 字符）
            separator_chars = set("+-=")
            if len(stripped) >= 10 and all(c in separator_chars for c in stripped[:10]):
                # 尝试提取分隔符中的标题
                # 移除首尾的分隔符字符，提取中间的内容
                title = _extract_title_from_separator(stripped)
                
                if current_section:
                    sections.append(current_section)
                
                current_section = {
                    "separator_line": i,
                    "separator": stripped,
                    "content": [],
                }
                
                if title:
                    current_section["title"] = title
                    
            elif current_section is not None:
                # 当前节段的内容行
                if stripped and not stripped.startswith(("+", "-", "=")):
                    current_section["content"].append(stripped)
            else:
                # 检测可能的节段标题（全大写、特殊格式等，但不是分隔符）
                if stripped and stripped.isupper() and len(stripped) < 50:
                    sections.append({
                        "separator_line": i,
                        "title": stripped,
                        "content": [],
                    })
    
    if current_section:
        sections.append(current_section)
    
    return sections


def _extract_title_from_separator(line: str) -> Optional[str]:
    """
    从分隔符行中提取标题
    
    例如：
    - `-------------------- Izkp Ahtpm Tlbnshvmni --------------------` -> `Izkp Ahtpm Tlbnshvmni`
    - `------------------------ Izkp  Wktwkmx ------------------------` -> `Izkp  Wktwkmx`
    """
    # 移除首尾的分隔符字符（+、-、=）
    stripped = line.strip()
    
    # 找到第一个非分隔符字符的位置
    start = 0
    for i, char in enumerate(stripped):
        if char not in "+-=":
            start = i
            break
    
    # 找到最后一个非分隔符字符的位置
    end = len(stripped)
    for i in range(len(stripped) - 1, -1, -1):
        if stripped[i] not in "+-=":
            end = i + 1
            break
    
    if start >= end:
        return None
    
    title = stripped[start:end].strip()
    
    # 如果提取的内容只包含分隔符字符，返回None
    if not title or all(c in "+-=" for c in title):
        return None
    
    return title

