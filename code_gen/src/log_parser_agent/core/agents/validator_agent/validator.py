"""
验证 Agent：验证生成代码的语法和逻辑（确定性验证）
"""
from typing import Dict, Any, Optional

from ...tools.code_validator import execute_and_validate, validate_generated_code
from ...tools.code_extractor import clean_code_response


class ValidatorAgent:
    """验证 Agent - 使用确定性验证而非LLM"""
    
    def __init__(self, llm=None):
        """
        初始化验证 Agent
        
        Args:
            llm: 已废弃，保留参数以保持兼容性
        """
        # LLM不再需要，但保留参数以保持向后兼容
        pass
    
    def validate(self, code: str, test_file_path: Optional[str] = None) -> Dict[str, Any]:
        """
        验证代码 - 使用确定性执行验证
        
        Args:
            code: Python 代码字符串
            test_file_path: 测试文件路径（如果代码需要输入文件）
            
        Returns:
            验证结果，包含：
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
        import time
        
        start_time = time.time()
        
        # 确保代码已经被正确提取（二次保护）
        # 如果代码包含中文标点，说明可能没有被正确提取
        cleaned_code = clean_code_response(code)
        
        # 使用确定性执行验证
        validation_result = execute_and_validate(cleaned_code, test_file_path)
        
        elapsed_time = time.time() - start_time
        print(f"⏱️  [性能] 验证阶段耗时: {elapsed_time:.2f}秒")
        
        # 如果执行失败，添加基础结构验证信息
        if not validation_result.get("syntax_valid", False):
            # 语法错误时，也进行基础结构检查以提供更多信息
            structure_check = validate_generated_code(code)
            validation_result["structure_check"] = structure_check.get("structure_check", {})
            validation_result["warnings"] = structure_check.get("warnings", [])
        
        return validation_result
