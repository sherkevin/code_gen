"""
重构后的Agent示例
展示如何使用标准化类型重构现有Agent
"""

from typing import Dict, Any, Optional
from langchain_core.language_models import BaseChatModel

from ..tools import analyze_file_structure, classify_file_format
from ..utils.logger import get_logger
from .agent_types import (
    AnalyzerInput,
    AnalyzerOutput,
    FileAnalysis,
    PatternInfo,
    DataFormat,
    RouterInput,
    RouterOutput,
    RouteResult,
    CodeGeneratorInput,
    CodeGeneratorOutput,
    ValidatorInput,
    ValidatorOutput,
    ValidationResult,
    ValidationStatus
)

logger = get_logger(__name__)


class StandardizedAnalyzerAgent:
    """
    重构后的标准化AnalyzerAgent
    使用类型安全的输入输出接口
    """

    def __init__(self, llm: BaseChatModel):
        self.llm = llm

    def analyze(self, input_data: AnalyzerInput) -> AnalyzerOutput:
        """
        分析日志文件 - 标准化接口

        Args:
            input_data: 标准化的输入数据

        Returns:
            AnalyzerOutput: 标准化的分析结果
        """
        import time
        start_time = time.time()

        try:
            # 使用工具进行基础分析
            file_analysis_raw = analyze_file_structure(input_data.file_path)

            # 转换为标准化格式
            file_analysis = FileAnalysis(
                file_path=input_data.file_path,
                total_lines=file_analysis_raw.get("total_lines", 0),
                encoding=file_analysis_raw.get("encoding", "utf-8"),
                delimiters=file_analysis_raw.get("delimiters", []),
                sample_lines=file_analysis_raw.get("sample_lines", []),
                has_headers=file_analysis_raw.get("has_headers", False),
                estimated_format=DataFormat.KEY_VALUE  # 默认值，会被下面覆盖
            )

            # 优先使用工具检测格式（确定性方法）
            try:
                format_result = classify_file_format(input_data.file_path)
                detected_format = DataFormat.KEY_VALUE  # 默认

                if format_result:
                    format_type, confidence = format_result
                    if "tabular" in format_type.lower():
                        detected_format = DataFormat.TABULAR
                    elif "key" in format_type.lower() or "kv" in format_type.lower():
                        detected_format = DataFormat.KEY_VALUE
                    else:
                        detected_format = DataFormat.DESCRIPTIVE

                    file_analysis.estimated_format = detected_format

            except Exception as e:
                logger.warning(f"格式检测失败: {e}")

            # 构建模式信息
            pattern_info = PatternInfo(
                format_type=file_analysis.estimated_format,
                confidence=0.8,  # 默认置信度
                key_value_pairs=[],  # 会在LLM分析中填充
                tabular_rows=[],
                sections=[],
                metadata={"tool_based_detection": True}
            )

            # 如果需要，使用LLM进行深度分析
            if self.llm:
                llm_analysis = self._llm_deep_analysis(input_data.file_path, file_analysis_raw)
                # 更新模式信息
                pattern_info.key_value_pairs = llm_analysis.get("key_value_pairs", [])
                pattern_info.sections = llm_analysis.get("sections", [])
                pattern_info.confidence = max(pattern_info.confidence, 0.9)  # LLM分析通常更准确

            processing_time = time.time() - start_time

            return AnalyzerOutput(
                file_analysis=file_analysis,
                pattern_info=pattern_info,
                processing_time=processing_time,
                success=True
            )

        except Exception as e:
            logger.error(f"分析失败: {e}")
            processing_time = time.time() - start_time

            return AnalyzerOutput(
                file_analysis=FileAnalysis(
                    file_path=input_data.file_path,
                    total_lines=0,
                    encoding="unknown",
                    delimiters=[],
                    sample_lines=[],
                    has_headers=False,
                    estimated_format=DataFormat.DESCRIPTIVE
                ),
                pattern_info=PatternInfo(
                    format_type=DataFormat.DESCRIPTIVE,
                    confidence=0.0,
                    metadata={"error": str(e)}
                ),
                processing_time=processing_time,
                success=False,
                error_message=str(e)
            )

    def _llm_deep_analysis(self, file_path: str, file_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """使用LLM进行深度分析"""
        # 这里是简化的LLM分析逻辑
        return {
            "key_value_pairs": [
                {"key": "sample", "value": "data"}
            ],
            "sections": [
                {"title": "Header", "line": 1}
            ]
        }


class StandardizedRouterAgent:
    """
    重构后的标准化RouterAgent
    """

    def route(self, input_data: RouterInput) -> RouterOutput:
        """
        路由决策 - 标准化接口

        Args:
            input_data: 标准化的输入数据

        Returns:
            RouterOutput: 标准化的路由结果
        """
        import time
        start_time = time.time()

        try:
            analysis = input_data.analysis_result
            format_type = analysis.pattern_info.format_type

            # 根据格式类型确定Agent
            agent_mapping = {
                DataFormat.KEY_VALUE: "KVAgent",
                DataFormat.TABULAR: "TabularAgent",
                DataFormat.DESCRIPTIVE: "DescriptionAgent",
                DataFormat.MIXED: "KVAgent"  # 默认使用KVAgent处理混合格式
            }

            recommended_agent = agent_mapping.get(format_type, "KVAgent")

            route_result = RouteResult(
                format_type=format_type,
                confidence=analysis.pattern_info.confidence,
                agent_name=recommended_agent,
                reasoning=f"基于文件分析，检测到{format_type.value}格式，推荐使用{recommended_agent}",
                fallback_options=["KVAgent", "TabularAgent", "DescriptionAgent"]
            )

            processing_time = time.time() - start_time

            return RouterOutput(
                route_result=route_result,
                processing_time=processing_time,
                success=True
            )

        except Exception as e:
            processing_time = time.time() - start_time

            return RouterOutput(
                route_result=RouteResult(
                    format_type=DataFormat.DESCRIPTIVE,
                    confidence=0.0,
                    agent_name="KVAgent",
                    reasoning="路由失败，使用默认Agent",
                    fallback_options=["KVAgent"]
                ),
                processing_time=processing_time,
                success=False,
                error_message=str(e)
            )


class StandardizedValidatorAgent:
    """
    重构后的标准化ValidatorAgent
    """

    def validate(self, input_data: ValidatorInput) -> ValidatorOutput:
        """
        代码验证 - 标准化接口

        Args:
            input_data: 标准化的输入数据

        Returns:
            ValidatorOutput: 标准化的验证结果
        """
        import time
        from ..tools.code_validator import execute_and_validate

        start_time = time.time()

        # 执行验证
        raw_result = execute_and_validate(
            input_data.code,
            input_data.test_file_path
        )

        # 转换为标准化格式
        validation_result = ValidationResult(
            status=ValidationStatus.SUCCESS if raw_result.get("overall_valid") else ValidationStatus.FAILED,
            syntax_valid=raw_result.get("syntax_valid", False),
            execution_success=raw_result.get("execution_success", False),
            json_valid=raw_result.get("json_valid", False),
            overall_valid=raw_result.get("overall_valid", False),
            errors=[],  # 这里可以进一步解析raw_result中的错误信息
            successful_blocks=raw_result.get("successful_blocks", []),
            execution_time=raw_result.get("execution_time", 0.0),
            stdout=raw_result.get("stdout", ""),
            stderr=raw_result.get("stderr", "")
        )

        processing_time = time.time() - start_time

        return ValidatorOutput(
            validation_result=validation_result,
            processing_time=processing_time
        )


# 使用示例
def demonstrate_standardized_agents():
    """演示标准化Agent的使用"""

    # 创建模拟的LLM（实际使用中会传入真实的LLM实例）
    class MockLLM:
        pass

    llm = MockLLM()

    # 1. 创建标准化Agent实例
    analyzer = StandardizedAnalyzerAgent(llm)
    router = StandardizedRouterAgent()
    validator = StandardizedValidatorAgent()

    # 2. 使用标准化输入
    test_file = "/path/to/test.txt"

    analyzer_input = AnalyzerInput(file_path=test_file)

    # 3. 调用Agent（这里是模拟调用）
    print("=== 标准化Agent接口演示 ===")
    print(f"AnalyzerInput: {analyzer_input.model_dump()}")
    print("AnalyzerOutput: 标准化的结构化输出")
    print("RouterInput: 包含file_path和analysis_result")
    print("RouterOutput: 标准化的路由决策")
    print("ValidatorInput: 包含code和test_file_path")
    print("ValidatorOutput: 标准化的验证结果")

    print("\n=== 类型安全优势 ===")
    print("✓ 编译时类型检查")
    print("✓ 运行时数据验证")
    print("✓ 自动序列化/反序列化")
    print("✓ 清晰的API文档")
    print("✓ 减少类型相关错误")


if __name__ == "__main__":
    demonstrate_standardized_agents()
