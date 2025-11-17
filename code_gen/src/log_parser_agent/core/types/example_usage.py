"""
标准化类型使用示例
展示如何在Agent中使用标准化的输入输出类型
"""

from .agent_types import (
    AnalyzerInput,
    AnalyzerOutput,
    RouterInput,
    RouterOutput,
    CodeGeneratorInput,
    CodeGeneratorOutput,
    ValidatorInput,
    ValidatorOutput,
    FileAnalysis,
    PatternInfo,
    DataFormat,
    ValidationStatus
)


def example_analyzer_usage():
    """分析器使用示例"""

    # 输入标准化
    analyzer_input = AnalyzerInput(
        file_path="/path/to/file.txt"
    )

    # 输出标准化
    file_analysis = FileAnalysis(
        file_path="/path/to/file.txt",
        total_lines=1000,
        encoding="utf-8",
        delimiters=[":"],
        estimated_format=DataFormat.KEY_VALUE
    )

    pattern_info = PatternInfo(
        format_type=DataFormat.KEY_VALUE,
        confidence=0.95,
        key_value_pairs=[
            {"key": "name", "value": "John"},
            {"key": "age", "value": "30"}
        ]
    )

    analyzer_output = AnalyzerOutput(
        file_analysis=file_analysis,
        pattern_info=pattern_info,
        processing_time=1.5,
        success=True
    )

    return analyzer_output


def example_validator_usage():
    """验证器使用示例"""

    # 输入标准化
    validator_input = ValidatorInput(
        code="print('hello world')",
        test_file_path="/path/to/test.txt"
    )

    # 输出标准化
    validator_output = ValidatorOutput(
        validation_result={
            "status": ValidationStatus.SUCCESS,
            "syntax_valid": True,
            "execution_success": True,
            "json_valid": True,
            "overall_valid": True,
            "errors": [],
            "successful_blocks": ["KeyValues"],
            "execution_time": 0.5,
            "stdout": '{"result": "success"}',
            "stderr": ""
        },
        processing_time=0.6
    )

    return validator_output


def validate_agent_interface(agent_method):
    """
    Agent接口验证装饰器
    确保Agent的输入输出符合标准化格式
    """
    def wrapper(*args, **kwargs):
        # 在这里可以添加输入验证逻辑
        result = agent_method(*args, **kwargs)

        # 在这里可以添加输出验证逻辑
        # 例如：检查result是否符合预期的BaseModel结构

        return result

    return wrapper


# 使用示例
if __name__ == "__main__":
    # 演示标准化输入输出
    analyzer_result = example_analyzer_usage()
    validator_result = example_validator_usage()

    print("Analyzer Output:", analyzer_result.model_dump_json(indent=2))
    print("Validator Output:", validator_result.model_dump_json(indent=2))
