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
    
    # 尝试提取markdown代码块
    # 匹配 ```python ... ``` 或 ``` ... ```
    code_block_pattern = r"```(?:python)?\s*\n(.*?)\n```"
    matches = re.findall(code_block_pattern, content, re.DOTALL)
    if matches:
        # 返回最后一个代码块（通常是最完整的）
        return matches[-1].strip()
    
    # 如果没有markdown代码块，尝试查找Python代码的开始标记
    # 查找第一个def、import、class或"""（文档字符串开始）
    python_start_patterns = [
        r"(import\s+\w+)",
        r"(from\s+\w+\s+import)",
        r"(def\s+\w+)",
        r"(class\s+\w+)",
        r'("""[\s\S]*?""")',
        r"('''[\s\S]*?''')",
    ]
    
    start_pos = None
    for pattern in python_start_patterns:
        match = re.search(pattern, content)
        if match:
            start_pos = match.start()
            break
    
    if start_pos is not None:
        # 从第一个Python关键字开始提取
        code = content[start_pos:]
        
        # 移除末尾可能的说明文字（查找最后一个有效的Python结构）
        # 尝试找到最后一个完整的代码块
        # 查找最后一个def、class或if __name__ == "__main__":
        end_patterns = [
            r'(if\s+__name__\s*==\s*["\']__main__["\']:[\s\S]*?)$',
            r'(if\s+__name__\s*==\s*["\']__main__["\']:[\s\S]*?)(?=\n\n|\n[^\s])',
        ]
        
        for pattern in end_patterns:
            match = re.search(pattern, code, re.MULTILINE)
            if match:
                code = code[:match.end()]
                break
        
        # 移除末尾的非代码内容（如果最后几行不是有效的Python）
        lines = code.split('\n')
        cleaned_lines = []
        in_code = False
        
        for i, line in enumerate(lines):
            stripped = line.strip()
            
            # 跳过明显的说明文字行
            if not in_code:
                # 检查是否是Python代码的开始
                if any(stripped.startswith(keyword) for keyword in ['import', 'from', 'def', 'class', '"', "'", '#']):
                    in_code = True
                    cleaned_lines.append(line)
                elif stripped and not any(c in stripped for c in ['，', '。', '：', '；']):  # 跳过包含中文标点的行
                    # 可能是代码，但需要检查
                    if re.match(r'^[a-zA-Z_#\s"\'\[\]{}():,=]+$', stripped):
                        in_code = True
                        cleaned_lines.append(line)
            else:
                # 已经在代码中，继续添加
                cleaned_lines.append(line)
                
                # 检查是否是代码的结束（遇到明显的说明文字）
                if stripped and i < len(lines) - 1:
                    # 如果下一行是明显的说明文字，停止
                    next_line = lines[i + 1].strip() if i + 1 < len(lines) else ""
                    if next_line and any(c in next_line for c in ['，', '。', '：', '；']) and not next_line.startswith('#'):
                        # 检查当前行是否是代码的合理结束
                        if any(stripped.endswith(end) for end in [':', ')', ']', '}', '"""', "'''"]):
                            break
        
        return '\n'.join(cleaned_lines) if cleaned_lines else code
    
    # 如果都找不到，返回原始内容（让后续验证处理）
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
    
    return code.strip()

