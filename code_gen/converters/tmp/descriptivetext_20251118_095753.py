"""
DescriptiveText 块处理脚本
自动生成：通用DescriptiveText块处理函数（可处理任意DescriptiveText块）
"""
from typing import Dict, Any, List

def process_descriptivetext_block(lines: List[str], start_line: int, end_line: int) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块（通用函数，可处理任意DescriptiveText块）
    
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

