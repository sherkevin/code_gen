"""
代码提取工具：从LLM响应中提取纯Python代码
"""
import re
from typing import Optional


def extract_python_code(llm_response: str) -> str:
    """
    从LLM响应中提取纯Python代码
    
    Args:
        llm_response: LLM的完整响应（可能包含说明文字）
        
    Returns:
        提取的纯Python代码字符串
    """
    # 移除前后空白
    content = llm_response.strip()
    
    if not content:
        return ""
    
    # 策略1: 优先提取markdown代码块
    # 匹配 ```python ... ``` 或 ``` ... ```
    code_block_pattern = r"```(?:python)?\s*\n(.*?)\n```"
    matches = re.findall(code_block_pattern, content, re.DOTALL)
    if matches:
        # 返回最后一个代码块（通常是最完整的）
        extracted = matches[-1].strip()
        # 验证提取的代码是否包含Python关键字
        if re.search(r'\b(import|from|def|class|if|for|while|try|except)\b', extracted):
            return extracted
    
    # 策略2: 逐行查找Python代码的开始位置
    # 跳过所有包含中文标点的说明文字行
    lines = content.split('\n')
    code_start_idx = None
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        # 跳过空行
        if not stripped:
            continue
        
        # 检查是否是Python代码的开始
        # 1. 以Python关键字开头（最可靠）
        if re.match(r'^\s*(import|from|def|class|if|for|while|try|except|#|@)', stripped):
            code_start_idx = i
            break
        
        # 2. 以引号开头（字符串或文档字符串）
        if stripped.startswith(('"', "'")):
            code_start_idx = i
            break
        
        # 3. 不包含中文标点，且看起来像代码
        if not any(c in stripped for c in ['，', '。', '：', '；', '（', '）', '【', '】', '《', '》']):
            # 检查是否包含Python关键字或操作符
            if re.search(r'\b(import|from|def|class|if|for|while|try|except|return|yield|pass|break|continue|raise|assert)\b', stripped) or \
               re.search(r'[=+\-*/%<>!&|()[\]{}:;,]', stripped):
                code_start_idx = i
                break
    
    if code_start_idx is not None:
        # 从第一个代码行开始提取
        code_lines = lines[code_start_idx:]
        
        # 过滤掉代码中间混入的说明文字行
        filtered_lines = []
        for line in code_lines:
            stripped = line.strip()
            # 跳过空行
            if not stripped:
                filtered_lines.append(line)
                continue
            
            # 跳过明显的说明文字行（包含中文标点且不是注释）
            if any(c in stripped for c in ['，', '。', '：', '；', '（', '）', '【', '】', '《', '》']):
                if not stripped.startswith('#'):
                    # 检查是否是代码的一部分（如字符串中的中文）
                    # 如果不在引号内，则跳过
                    if not (stripped.startswith(('"', "'")) or stripped.endswith(('"', "'"))):
                        continue
            
            filtered_lines.append(line)
        
        # 查找代码的结束位置（从后往前查找）
        code_end_idx = len(filtered_lines)
        
        for i in range(len(filtered_lines) - 1, -1, -1):
            line = filtered_lines[i].strip()
            if not line:
                continue
            
            # 如果遇到明显的说明文字（包含中文标点且不是注释），停止
            if any(c in line for c in ['，', '。', '：', '；', '（', '）', '【', '】']) and not line.startswith('#'):
                # 检查上一行是否是代码的合理结束
                if i > 0:
                    prev_line = filtered_lines[i - 1].strip()
                    if any(prev_line.endswith(end) for end in [':', ')', ']', '}', '"""', "'''", 'pass', 'break', 'continue', 'return']):
                        code_end_idx = i
                        break
                else:
                    code_end_idx = i
                    break
        
        code_lines = filtered_lines[:code_end_idx]
        extracted_code = '\n'.join(code_lines).strip()
        
        # 验证提取的代码是否有效（至少包含一个Python关键字）
        if re.search(r'\b(import|from|def|class|if|for|while|try|except)\b', extracted_code):
            return extracted_code
    
    # 策略3: 如果都找不到，尝试提取所有看起来像代码的行
    code_lines = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        
        # 跳过明显的说明文字行（包含中文标点且不是注释）
        if any(c in stripped for c in ['，', '。', '：', '；', '（', '）', '【', '】', '《', '》']):
            if not stripped.startswith('#'):
                continue
        
        # 如果包含Python关键字或操作符，认为是代码
        if re.search(r'\b(import|from|def|class|if|for|while|try|except|return|yield|pass|break|continue|raise|assert)\b', stripped) or \
           re.search(r'[=+\-*/%<>!&|()[\]{}:;,]', stripped):
            code_lines.append(line)
    
    if code_lines:
        extracted = '\n'.join(code_lines).strip()
        # 再次验证
        if re.search(r'\b(import|from|def|class|if|for|while|try|except)\b', extracted):
            return extracted
    
    # 如果都找不到，返回原始内容（让后续验证处理）
    # 但先尝试移除明显的中文说明文字
    cleaned_lines = []
    for line in lines:
        stripped = line.strip()
        if stripped and any(c in stripped for c in ['，', '。', '：', '；', '（', '）', '【', '】', '《', '》']):
            if not stripped.startswith('#'):
                continue
        cleaned_lines.append(line)
    
    if cleaned_lines:
        return '\n'.join(cleaned_lines).strip()
    
    return content


def clean_code_response(response: str) -> str:
    """
    清理LLM响应，提取纯代码
    
    Args:
        response: LLM响应字符串
        
    Returns:
        清理后的代码字符串
    """
    code = extract_python_code(response)
    
    # 移除可能的BOM标记
    if code.startswith('\ufeff'):
        code = code[1:]
    
    # 移除可能的UTF-8 BOM
    if code.startswith('\xef\xbb\xbf'):
        code = code[3:]
    
    # 最后检查：如果代码开头仍然包含中文标点，尝试移除第一行
    lines = code.split('\n')
    if lines:
        first_line = lines[0].strip()
        if first_line and any(c in first_line for c in ['，', '。', '：', '；', '（', '）', '【', '】', '《', '》']):
            if not first_line.startswith('#'):
                # 移除第一行，重新提取
                code = '\n'.join(lines[1:]).strip()
                code = extract_python_code(code)
    
    return code.strip()
