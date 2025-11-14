"""
代码验证工具：验证生成代码的语法和逻辑
"""
import ast
import sys
import subprocess
import tempfile
import os
import json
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


def execute_and_validate(
    code: str, 
    test_file_path: Optional[str] = None,
    timeout: int = 30
) -> Dict[str, Any]:
    """
    执行代码并验证输出
    
    Args:
        code: Python代码字符串
        test_file_path: 测试文件路径（如果代码需要输入文件）
        timeout: 执行超时时间（秒）
        
    Returns:
        验证结果字典，包含：
        - overall_valid: 是否完全有效
        - syntax_valid: 语法是否有效
        - execution_success: 执行是否成功
        - stderr: 标准错误输出
        - stdout: 标准输出
        - json_valid: JSON格式是否有效
        - errors: 错误列表
        - partial_success: 是否有部分成功
        - successful_blocks: 成功的块类型列表
    """
    result = {
        "overall_valid": False,
        "syntax_valid": False,
        "execution_success": False,
        "stderr": "",
        "stdout": "",
        "json_valid": False,
        "errors": [],
        "partial_success": False,
        "successful_blocks": [],
    }
    
    # 1. 语法验证
    syntax_ok, syntax_error, _ = validate_python_syntax(code)
    result["syntax_valid"] = syntax_ok
    if not syntax_ok:
        result["errors"].append(f"语法错误: {syntax_error}")
        return result
    
    # 2. 创建临时文件保存代码
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
        temp_code_path = f.name
        f.write(code)
    
    try:
        # 3. 执行代码
        # 如果代码需要输入文件，使用test_file_path作为参数
        cmd = [sys.executable, temp_code_path]
        if test_file_path and os.path.exists(test_file_path):
            cmd.append(test_file_path)
        
        process = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=os.path.dirname(temp_code_path) if temp_code_path else None
        )
        
        result["stdout"] = process.stdout
        result["stderr"] = process.stderr
        result["execution_success"] = process.returncode == 0
        
        # 4. 解析错误信息
        if process.returncode != 0:
            # 提取具体错误类型和位置
            stderr_lines = process.stderr.split('\n')
            for line in stderr_lines:
                if 'Error' in line or 'Exception' in line:
                    result["errors"].append(line.strip())
                elif 'File' in line and 'line' in line:
                    result["errors"].append(line.strip())
        
        # 5. 验证JSON输出
        if result["execution_success"] and result["stdout"]:
            try:
                # 尝试解析JSON输出
                json_output = json.loads(result["stdout"])
                result["json_valid"] = True
                
                # 检查输出结构是否符合预期格式
                if isinstance(json_output, dict):
                    # 检查是否有sections或blocks
                    if "sections" in json_output:
                        # 识别成功的块类型
                        for section in json_output.get("sections", []):
                            for block in section.get("blocks", []):
                                block_type = block.get("blockType", "")
                                if block_type:
                                    result["successful_blocks"].append(block_type)
                    
                    # 如果有成功的块，标记为部分成功
                    if result["successful_blocks"]:
                        result["partial_success"] = True
                
            except json.JSONDecodeError as e:
                result["json_valid"] = False
                result["errors"].append(f"JSON解析错误: {str(e)}")
            except Exception as e:
                result["errors"].append(f"输出验证错误: {str(e)}")
        
        # 6. 综合判断
        result["overall_valid"] = (
            result["syntax_valid"] and 
            result["execution_success"] and 
            result["json_valid"]
        )
        
    except subprocess.TimeoutExpired:
        result["errors"].append(f"代码执行超时（超过{timeout}秒）")
    except Exception as e:
        result["errors"].append(f"执行过程出错: {str(e)}")
    finally:
        # 清理临时文件（增强错误处理）
        if 'temp_code_path' in locals():
            try:
                if os.path.exists(temp_code_path):
                    os.unlink(temp_code_path)
            except OSError as e:
                # 记录清理失败但不影响主流程
                import logging
                logger = logging.getLogger(__name__)
                logger.warning(f"清理临时文件失败: {temp_code_path}, 错误: {e}")
            except Exception as e:
                # 捕获其他可能的异常
                import logging
                logger = logging.getLogger(__name__)
                logger.error(f"清理临时文件时发生未知错误: {temp_code_path}, 错误: {e}", exc_info=True)
    
    return result

