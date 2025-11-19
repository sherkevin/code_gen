def split_block(file_path: str) -> List[Dict[str, Any]]:
    """
    识别文件中的块并生成块配置
    
    该函数基于文件格式规则动态识别块，适用于同一类文件格式的所有文件。
    
    Args:
        file_path: 输入文件路径
        
    Returns:
        blocks_config列表，格式：
        [
            {
                "id": int,
                "start_line": int,
                "end_line": int,
                "block_type": str,  # "KeyValues" | "Table" | "DescriptiveText"
                "handler_func": str  # "process_keyvalues_block" | "process_table_block" | "process_descriptivetext_block"
            },
            ...
        ]
    """
    import re
    from typing import List, Dict, Any
    
    # 读取文件所有行
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        all_lines = f.readlines()
    
    # 识别section边界
    section_map = {}
    current_section_id = 1
    current_section = {
        "section_title": None,
        "section_separator_line": None,
        "section_id": current_section_id,
    }
    
    # Section分隔符模式：+---+格式，但不包含|字符
    section_separator_pattern = re.compile(r'^\+[-=]{10,}(\+[-=]{10,})*\+?\s*$')
    
    for i, line in enumerate(all_lines, 1):  # 1-based
        stripped = line.strip()
        
        # 如果包含|字符，这是表格的一部分，不是section分隔符
        if '|' in stripped:
            section_map[i] = current_section
        elif section_separator_pattern.match(stripped):
            # 创建新section
            current_section_id += 1
            current_section = {
                "section_title": None,
                "section_separator_line": i,
                "section_id": current_section_id,
            }
            section_map[i] = current_section
        elif len(stripped) > 10:
            # 检查其他类型的分隔符
            separator_chars = sum(1 for c in stripped if c in "-=+")
            if separator_chars >= len(stripped) * 0.5 and '|' not in stripped:
                # 提取section标题
                title_match = re.search(r"[-=+]{3,}\s*([^-=+]+?)\s*[-=+]{3,}", stripped)
                if title_match:
                    section_title = title_match.group(1).strip()
                    current_section_id += 1
                    current_section = {
                        "section_title": section_title,
                        "section_separator_line": i,
                        "section_id": current_section_id,
                    }
                    section_map[i] = current_section
                else:
                    current_section_id += 1
                    current_section = {
                        "section_title": None,
                        "section_separator_line": i,
                        "section_id": current_section_id,
                    }
                    section_map[i] = current_section
            else:
                section_map[i] = current_section
        else:
            section_map[i] = current_section
    
    def detect_line_format(line: str) -> str:
        """检测单行的格式类型"""
        stripped = line.strip()
        
        if not stripped:
            return "description"
        
        # 优先检测：如果包含|字符，可能是表格的一部分
        if '|' in stripped:
            if ('+' in stripped or '-' in stripped or '=' in stripped) and stripped.count('|') >= 2:
                return "tabular"
            elif stripped.count('|') >= 2:
                return "tabular"
        
        # 检测表格分隔线（=分隔线，包含|字符）
        if stripped.startswith(("+", "-", "=")) and '|' in stripped:
            if stripped.count('=') >= len(stripped) * 0.3 and stripped.count('|') >= 2:
                return "tabular"
        
        # Section分割线：不包含|字符的纯分隔符
        if stripped.startswith(("+", "-", "=", "#")) and '|' not in stripped:
            return "description"
        
        # 检测键值对
        colon_pos = stripped.find(":")
        equal_pos = stripped.find("=")
        
        # 检测冒号分隔的键值对
        if colon_pos > 0:
            before_colon = stripped[:colon_pos].strip()
            after_colon = stripped[colon_pos+1:].strip()
            
            if len(before_colon) > 0 and len(after_colon) > 0:
                if re.search(r"[A-Za-z0-9]", before_colon):
                    return "key_value"
        
        # 检测等号分隔的键值对
        if equal_pos > 0:
            before_equal = stripped[:equal_pos].strip()
            after_equal = stripped[equal_pos+1:].strip()
            
            if len(before_equal) > 0 and len(after_equal) > 0:
                if re.search(r"[A-Za-z0-9]", before_equal):
                    return "key_value"
        
        # 检测表格（兜底）
        table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
        if table_row_pattern.match(stripped):
            return "tabular"
        
        # 检测其他表格分隔符
        separators = ["\t", ",", ";"]
        for sep in separators:
            parts = stripped.split(sep)
            if len(parts) >= 3:
                if all(len(p.strip()) > 0 for p in parts[:3]):
                    return "tabular"
        
        # 默认描述性文本
        return "description"
    
    def format_to_block_type(format_type: str) -> str:
        """将格式类型转换为blockType"""
        mapping = {
            "key_value": "KeyValues",
            "tabular": "Table",
            "description": "DescriptiveText",
        }
        return mapping.get(format_type, "DescriptiveText")
    
    # 按格式拆分块
    blocks_config = []
    current_block = None
    block_id = 0
    
    for i, line in enumerate(all_lines, 1):  # 1-based
        stripped = line.strip()
        
        # 检测当前行的格式类型
        line_format = detect_line_format(line)
        
        # 检查是否是分隔符行
        is_separator = False
        is_table_separator = False
        
        # 优先检查：如果当前块是Table类型，且当前行是表格分隔线，继续添加到当前块
        if (current_block and 
            current_block["block_type"] == "Table" and
            len(stripped) > 10):
            separator_chars = sum(1 for c in stripped if c in "-=+")
            if separator_chars >= len(stripped) * 0.5:
                if (stripped.count('=') >= len(stripped) * 0.3 and '|' in stripped):
                    if i < len(all_lines):
                        next_line = all_lines[i].strip()
                        if '|' in next_line and next_line.count('|') >= 2:
                            is_table_separator = True
                    if not is_table_separator and stripped.count('=') >= len(stripped) * 0.3 and '|' in stripped:
                        is_table_separator = True
                    
                    if is_table_separator:
                        current_block["end_line"] = i
                        continue
        
        # 检查是否是其他分隔符行
        if len(stripped) > 10:
            separator_chars = sum(1 for c in stripped if c in "-=+")
            if separator_chars >= len(stripped) * 0.5:
                if '|' in stripped:
                    if current_block and current_block["block_type"] == "Table":
                        current_block["end_line"] = i
                        continue
                    is_separator = False
                else:
                    is_separator = True
                
                if is_separator and not is_table_separator:
                    if current_block:
                        current_block["end_line"] = i - 1
                        blocks_config.append(current_block)
                        current_block = None
                    continue
        
        # 获取当前行的section信息
        section_info = section_map.get(i)
        if section_info is None:
            section_info = {
                "section_title": None,
                "section_separator_line": None,
                "section_id": 1,
            }
        
        # 特殊处理：如果当前块是Table类型，且当前行也是表格行，继续添加到当前块
        if (current_block and 
            current_block["block_type"] == "Table" and
            (line_format == "tabular" or is_table_separator)):
            current_block["end_line"] = i
            continue
        
        # 如果格式变化或section变化，创建新块
        is_title_line = False
        if line_format == "description" and stripped.endswith(":"):
            if i < len(all_lines):
                next_line = all_lines[i].strip()
                next_format = detect_line_format(next_line)
                if next_format == "key_value":
                    is_title_line = True
                    line_format = "key_value"
        
        should_split = False
        if current_block is None:
            should_split = False
        elif current_block["block_type"] != format_to_block_type(line_format):
            if (current_block["block_type"] == "KeyValues" and 
                is_title_line and 
                line_format == "key_value"):
                should_split = False
            else:
                should_split = True
        elif current_block.get("section_id", 1) != section_info.get("section_id", 1):
            if (current_block["block_type"] == "Table" and 
                line_format == "tabular"):
                should_split = False
            else:
                should_split = True
        else:
            should_split = False
        
        if current_block is None:
            block_id += 1
            block_type = format_to_block_type(line_format)
            if block_type == "KeyValues":
                handler_func = "process_keyvalues_block"
            elif block_type == "Table":
                handler_func = "process_table_block"
            else:
                handler_func = "process_descriptivetext_block"
            current_block = {
                "id": block_id,
                "start_line": i,
                "end_line": i,
                "block_type": block_type,
                "handler_func": handler_func,
                "section_id": section_info.get("section_id", 1),
            }
        elif should_split:
            current_block["end_line"] = i - 1
            blocks_config.append(current_block)
            
            block_id += 1
            block_type = format_to_block_type(line_format)
            if block_type == "KeyValues":
                handler_func = "process_keyvalues_block"
            elif block_type == "Table":
                handler_func = "process_table_block"
            else:
                handler_func = "process_descriptivetext_block"
            current_block = {
                "id": block_id,
                "start_line": i,
                "end_line": i,
                "block_type": block_type,
                "handler_func": handler_func,
                "section_id": section_info.get("section_id", 1),
            }
        else:
            current_block["end_line"] = i
    
    # 保存最后一个块
    if current_block:
        blocks_config.append(current_block)
    
    return blocks_config
