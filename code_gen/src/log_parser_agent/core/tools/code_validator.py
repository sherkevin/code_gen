"""
代码验证工具：验证生成代码的语法和逻辑
"""
import ast
import sys
from typing import Dict, List, Tuple, Any, Optional


def validate_python_syntax(code: str) -> Tuple[bool, Optional[str], Optional[List[str]]]:
    """
    验证 Python 代码语法
    
    Returns:
        (是否有效, 错误信息, 警告列表)
    """
    try:
        ast.parse(code)
        return True, None, []
    except SyntaxError as e:
        error_msg = f"语法错误 (行 {e.lineno}): {e.msg}\n位置: {e.text}"
        return False, error_msg, []
    except Exception as e:
        return False, f"解析错误: {str(e)}", []


def validate_code_structure(code: str) -> Dict[str, Any]:
    """
    验证代码结构（检查关键组件）
    
    Returns:
        验证结果字典
    """
    result = {
        "has_main": False,
        "has_argparse": False,
        "has_error_handling": False,
        "has_logging": False,
        "has_json_output": False,
        "warnings": [],
    }
    
    try:
        tree = ast.parse(code)
    except Exception:
        result["warnings"].append("无法解析代码树")
        return result
    
    # 检查关键导入
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.append(node.module)
    
    # 检查 argparse
    if "argparse" in imports:
        result["has_argparse"] = True
    else:
        result["warnings"].append("未导入 argparse 模块")
    
    # 检查 logging
    if "logging" in imports:
        result["has_logging"] = True
    else:
        result["warnings"].append("未导入 logging 模块")
    
    # 检查 json
    if "json" in imports:
        result["has_json_output"] = True
    else:
        result["warnings"].append("未导入 json 模块")
    
    # 检查 __main__ 块
    for node in ast.walk(tree):
        if isinstance(node, ast.If):
            if isinstance(node.test, ast.Compare):
                if isinstance(node.test.left, ast.Name) and node.test.left.id == "__name__":
                    result["has_main"] = True
                    break
    
    if not result["has_main"]:
        result["warnings"].append("未找到 if __name__ == '__main__' 块")
    
    # 检查错误处理（try-except）
    has_try_except = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Try):
            has_try_except = True
            break
    
    result["has_error_handling"] = has_try_except
    if not has_try_except:
        result["warnings"].append("未找到错误处理代码（try-except）")
    
    # 检查文件操作
    has_file_open = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                has_file_open = True
                break
    
    if not has_file_open:
        result["warnings"].append("未找到文件打开操作")
    
    return result


def check_code_quality(code: str) -> List[str]:
    """
    检查代码质量
    
    Returns:
        质量建议列表
    """
    suggestions = []
    
    # 检查是否有文档字符串
    if '"""' not in code and "'''" not in code:
        suggestions.append("建议添加模块和函数文档字符串")
    
    # 检查代码长度
    lines = code.split("\n")
    if len(lines) > 500:
        suggestions.append("代码较长，考虑拆分为多个函数或模块")
    elif len(lines) < 50:
        suggestions.append("代码较短，可能需要更多功能（如错误处理、日志等）")
    
    # 检查是否有注释
    comment_lines = sum(1 for line in lines if line.strip().startswith("#"))
    if comment_lines < len(lines) * 0.1:
        suggestions.append("建议添加更多注释以提高代码可读性")
    
    return suggestions


def validate_generated_code(code: str) -> Dict[str, Any]:
    """
    完整验证生成的代码
    
    Returns:
        验证报告
    """
    report = {
        "valid": False,
        "syntax_valid": False,
        "structure_check": {},
        "quality_suggestions": [],
        "errors": [],
        "warnings": [],
    }
    
    # 语法验证
    syntax_ok, syntax_error, _ = validate_python_syntax(code)
    report["syntax_valid"] = syntax_ok
    if not syntax_ok:
        report["errors"].append(f"语法错误: {syntax_error}")
        return report
    
    # 结构验证
    structure = validate_code_structure(code)
    report["structure_check"] = structure
    report["warnings"].extend(structure.get("warnings", []))
    
    # 质量检查
    quality = check_code_quality(code)
    report["quality_suggestions"] = quality
    
    # 综合判断
    required_checks = [
        structure.get("has_main", False),
        structure.get("has_error_handling", False),
    ]
    
    if all(required_checks):
        report["valid"] = True
    else:
        report["warnings"].append("代码缺少必要的组件")
    
    return report

