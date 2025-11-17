"""
标准化数据类型定义
为所有Agent提供统一的输入输出接口规范
"""

# 导入所有标准化类型定义
from .agent_types import (  # type: ignore[attr-defined]
    # Agent输入输出接口
    AnalyzerInput,
    AnalyzerOutput,
    RouterInput,
    RouterOutput,
    CodeGeneratorInput,
    CodeGeneratorOutput,
    ValidatorInput,
    ValidatorOutput,
    # 数据结构
    FileAnalysis,
    PatternInfo,
    RouteResult,
    ValidationResult,
    ValidationError,
    LLMAnalysis,
    AnalysisSummary,
    CodeGenerationRequest,
    # 枚举类型
    DataFormat,
    ValidationStatus,
)

__all__ = [
    "AnalyzerInput",
    "AnalyzerOutput",
    "RouterInput",
    "RouterOutput",
    "CodeGeneratorInput",
    "CodeGeneratorOutput",
    "ValidatorInput",
    "ValidatorOutput",
    "FileAnalysis",
    "PatternInfo",
    "RouteResult",
    "ValidationResult",
    "ValidationError",
    "LLMAnalysis",
    "AnalysisSummary",
    "CodeGenerationRequest",
    "DataFormat",
    "ValidationStatus",
]
