"""
代码块解析工具：通过注释标记识别和操作代码块
"""
import re
from typing import Dict, Any, Optional, List


def parse_code_sections(code: str) -> Dict[str, Dict[str, Any]]:
    """
    解析代码，识别所有代码块
    
    Args:
        code: Python代码字符串
        
    Returns:
        包含各代码块信息的字典，格式：
        {
            "table": {"start": int, "end": int, "content": str},
            "kv": {"start": int, "end": int, "content": str},
            "description": {"start": int, "end": int, "content": str},
            "metadata": {"start": int, "end": int, "content": str},
            "main": {"start": int, "end": int, "content": str},
        }
    """
    lines = code.split('\n')
    sections = {}
    
    # 定义代码块类型和对应的标记
    section_types = {
        "table": ("TABLE_START", "TABLE_END"),
        "kv": ("KV_START", "KV_END"),
        "description": ("DESCRIPTION_START", "DESCRIPTION_END"),
        "metadata": ("METADATA_START", "METADATA_END"),
        "main": ("MAIN_START", "MAIN_END"),
    }
    
    for section_type, (start_marker, end_marker) in section_types.items():
        start_pattern = re.compile(rf"#\s*SECTION:\s*{start_marker}")
        end_pattern = re.compile(rf"#\s*SECTION:\s*{end_marker}")
        
        start_line = None
        end_line = None
        
        for i, line in enumerate(lines):
            if start_pattern.search(line):
                start_line = i
            elif end_pattern.search(line) and start_line is not None:
                end_line = i
                break
        
        if start_line is not None and end_line is not None:
            # 提取代码块内容（不包括标记行）
            content_lines = lines[start_line + 1:end_line]
            content = '\n'.join(content_lines)
            
            sections[section_type] = {
                "start": start_line,
                "end": end_line,
                "content": content,
                "start_marker_line": start_line,
                "end_marker_line": end_line,
            }
    
    return sections


def extract_section_code(code: str, section_type: str) -> Optional[str]:
    """
    提取指定类型的代码块
    
    Args:
        code: Python代码字符串
        section_type: 代码块类型（"table", "kv", "description", "metadata", "main"）
        
    Returns:
        代码块内容字符串，如果未找到则返回None
    """
    sections = parse_code_sections(code)
    if section_type in sections:
        return sections[section_type]["content"]
    return None


def replace_section_code(code: str, section_type: str, new_content: str) -> str:
    """
    替换指定类型的代码块
    
    Args:
        code: Python代码字符串
        section_type: 代码块类型（"table", "kv", "description", "metadata", "main"）
        new_content: 新的代码块内容
        
    Returns:
        替换后的完整代码字符串
    """
    sections = parse_code_sections(code)
    
    if section_type not in sections:
        # 如果代码块不存在，返回原代码
        return code
    
    section_info = sections[section_type]
    lines = code.split('\n')
    
    # 构建新代码：保留标记行，替换中间内容
    start_line = section_info["start_marker_line"]
    end_line = section_info["end_marker_line"]
    
    # 获取标记行
    start_marker = lines[start_line]
    end_marker = lines[end_line]
    
    # 构建新代码块
    new_lines = lines[:start_line + 1]  # 保留开始标记之前的所有行和开始标记行
    new_lines.extend(new_content.split('\n'))  # 添加新内容
    new_lines.append(end_marker)  # 添加结束标记行
    new_lines.extend(lines[end_line + 1:])  # 保留结束标记之后的所有行
    
    return '\n'.join(new_lines)


def get_section_types() -> List[str]:
    """
    获取所有支持的代码块类型
    
    Returns:
        代码块类型列表
    """
    return ["table", "kv", "description", "metadata", "main"]

