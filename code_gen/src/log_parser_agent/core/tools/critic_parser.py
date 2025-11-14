"""
评判反馈解析工具：解析Markdown格式的评判反馈
"""
import re
from typing import Dict, Optional


def parse_critic_feedback(markdown_content: str) -> Dict[str, str]:
    """
    解析Markdown格式的评判反馈
    
    Args:
        markdown_content: Markdown格式的评判内容
        
    Returns:
        包含各评价内容的字典，格式：
        {
            "overall": "整体评价内容",
            "table": "表格评价内容",
            "kv": "KV评价内容",
            "description": "描述评价内容",
        }
    """
    feedback = {
        "overall": "",
        "table": "",
        "kv": "",
        "description": "",
    }
    
    # 定义标题模式（支持中英文）
    patterns = {
        "overall": [
            r"^##\s*整体评价\s*$",
            r"^##\s*Overall\s*$",
            r"^##\s*Overall\s+Evaluation\s*$",
            r"^##\s*整体\s*$",
        ],
        "table": [
            r"^##\s*表格评价\s*$",
            r"^##\s*Table\s*$",
            r"^##\s*Table\s+Evaluation\s*$",
            r"^##\s*表格\s*$",
        ],
        "kv": [
            r"^##\s*KV评价\s*$",
            r"^##\s*Key-Value\s*$",
            r"^##\s*KV\s*$",
            r"^##\s*KeyValue\s*$",
            r"^##\s*键值对评价\s*$",
            r"^##\s*键值对\s*$",
        ],
        "description": [
            r"^##\s*描述评价\s*$",
            r"^##\s*Description\s*$",
            r"^##\s*Description\s+Evaluation\s*$",
            r"^##\s*描述\s*$",
            r"^##\s*DescriptiveText\s*$",
        ],
    }
    
    lines = markdown_content.split('\n')
    current_section = None
    current_content = []
    
    for line in lines:
        # 检查是否是标题行
        section_found = False
        for section_type, section_patterns in patterns.items():
            for pattern in section_patterns:
                if re.match(pattern, line, re.IGNORECASE):
                    # 保存之前的内容
                    if current_section:
                        feedback[current_section] = '\n'.join(current_content).strip()
                    
                    # 开始新章节
                    current_section = section_type
                    current_content = []
                    section_found = True
                    break
            
            if section_found:
                break
        
        # 如果不是标题行，添加到当前章节内容
        if not section_found and current_section:
            current_content.append(line)
    
    # 保存最后一个章节
    if current_section:
        feedback[current_section] = '\n'.join(current_content).strip()
    
    return feedback


def has_feedback(feedback_dict: Dict[str, str]) -> bool:
    """
    检查是否有任何反馈内容
    
    Args:
        feedback_dict: 反馈字典
        
    Returns:
        如果有任何非空反馈则返回True
    """
    return any(value.strip() for value in feedback_dict.values())


def get_feedback_summary(feedback_dict: Dict[str, str]) -> str:
    """
    获取反馈摘要
    
    Args:
        feedback_dict: 反馈字典
        
    Returns:
        反馈摘要字符串
    """
    summary_parts = []
    
    if feedback_dict.get("overall"):
        summary_parts.append(f"整体评价: {feedback_dict['overall'][:100]}...")
    
    if feedback_dict.get("table"):
        summary_parts.append(f"表格评价: {feedback_dict['table'][:100]}...")
    
    if feedback_dict.get("kv"):
        summary_parts.append(f"KV评价: {feedback_dict['kv'][:100]}...")
    
    if feedback_dict.get("description"):
        summary_parts.append(f"描述评价: {feedback_dict['description'][:100]}...")
    
    return "\n".join(summary_parts) if summary_parts else "无反馈内容"

