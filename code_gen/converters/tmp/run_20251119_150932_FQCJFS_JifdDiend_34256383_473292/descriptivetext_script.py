"""
DescriptiveText 块处理脚本
自动生成：通用DescriptiveText块处理函数（可处理任意DescriptiveText块）
"""
from typing import Dict, Any, List

def process_descriptivetext_block(content: str) -> Dict[str, Any]:
    """
    处理 DescriptiveText 块（通用函数，可处理任意DescriptiveText块）
    
    Args:
        content: 块的原始文本内容（来自blocks.json）
        
    Returns:
        符合 DescriptiveText output.json 格式的字典
    """
    result = {
        "blockType": "DescriptiveText",
        "text": "",
    }
    
    # 将content按行分割（保留原始行结构）
    block_lines = content.split("\n") if content else []
    
    # 合并文本
    text_lines = []
    for line in block_lines:
        stripped = line.strip()
        if stripped and not stripped.startswith(("+", "-", "=", "#")):
            text_lines.append(stripped)
    
    result["text"] = " ".join(text_lines)
    
    return result

