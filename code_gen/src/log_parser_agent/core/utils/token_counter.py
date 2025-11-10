"""
Token 计数工具：用于诊断和优化 LLM 调用
"""
from typing import List, Dict, Any

# 尝试导入 tiktoken，如果不可用则使用估算方法
try:
    import tiktoken
    TIKTOKEN_AVAILABLE = True
except ImportError:
    TIKTOKEN_AVAILABLE = False


def count_tokens(text: str, model: str = "gpt-4") -> int:
    """
    计算文本的 token 数量
    
    Args:
        text: 输入文本
        model: 模型名称（用于选择编码器）
        
    Returns:
        token 数量
    """
    if TIKTOKEN_AVAILABLE:
        try:
            # 使用 tiktoken 计算 token
            encoding = tiktoken.encoding_for_model(model)
            return len(encoding.encode(text))
        except Exception:
            # 如果模型不支持，使用 cl100k_base 编码（GPT-4 使用）
            try:
                encoding = tiktoken.get_encoding("cl100k_base")
                return len(encoding.encode(text))
            except Exception:
                pass
    
    # 如果 tiktoken 不可用或失败，使用简单估算
    # 粗略估算：1 token ≈ 4 个字符（中文）或 0.75 个单词（英文）
    # 使用更保守的估算：1 token ≈ 3 个字符
    return len(text) // 3


def count_message_tokens(messages: List[Dict[str, str]], model: str = "gpt-4") -> int:
    """
    计算消息列表的总 token 数量
    
    Args:
        messages: 消息列表，每个消息包含 'role' 和 'content'
        model: 模型名称
        
    Returns:
        总 token 数量
    """
    total = 0
    for msg in messages:
        if isinstance(msg, dict):
            content = msg.get('content', '')
        else:
            # 可能是 LangChain Message 对象
            content = getattr(msg, 'content', '')
        
        total += count_tokens(content, model)
        # 添加消息格式的额外 token（role, 格式等）
        total += 4
    
    return total


def format_token_info(text: str, label: str = "文本", model: str = "gpt-4") -> str:
    """
    格式化 token 信息用于显示
    
    Args:
        text: 输入文本
        label: 标签
        model: 模型名称
        
    Returns:
        格式化的信息字符串
    """
    token_count = count_tokens(text, model)
    char_count = len(text)
    lines_count = text.count('\n') + 1
    
    return f"{label}: {token_count:,} tokens, {char_count:,} 字符, {lines_count} 行"


def truncate_text(text: str, max_tokens: int, model: str = "gpt-4") -> str:
    """
    截断文本到指定的最大 token 数量
    
    Args:
        text: 输入文本
        max_tokens: 最大 token 数量
        model: 模型名称
        
    Returns:
        截断后的文本
    """
    try:
        encoding = tiktoken.encoding_for_model(model)
        tokens = encoding.encode(text)
        
        if len(tokens) <= max_tokens:
            return text
        
        # 截断到最大 token 数量
        truncated_tokens = tokens[:max_tokens]
        return encoding.decode(truncated_tokens)
    except Exception:
        # 如果 tiktoken 不可用，使用字符数估算
        # 粗略估算：1 token ≈ 3 个字符
        max_chars = max_tokens * 3
        if len(text) <= max_chars:
            return text
        return text[:max_chars]

