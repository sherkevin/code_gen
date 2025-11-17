"""
工具包装模块：将现有工具函数包装为LangChain Tool
"""
from typing import List, Optional, Dict, Any
from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field

from .file_analyzer import analyze_file_structure, generate_analysis_summary
from .pattern_detector import (
    detect_pattern_type,
    extract_key_value_pairs,
    extract_tabular_structure,
    extract_hierarchical_structure,
    analyze_sections,
)
from .code_generator import generate_code_template
from .code_validator import validate_generated_code, execute_and_validate
from .table_detector import (
    detect_table_format,
    detect_key_value_format,
    classify_file_format,
    parse_table_structure,
)


# ==================== 输入模型定义 ====================

class AnalyzeFileStructureInput(BaseModel):
    """分析文件结构工具输入"""
    file_path: str = Field(description="要分析的文件路径")
    sample_lines: Optional[int] = Field(default=None, description="采样行数（已废弃，保留兼容性）")


class DetectPatternTypeInput(BaseModel):
    """检测模式类型工具输入"""
    lines: List[str] = Field(description="文件行列表")


class ExtractKeyValuePairsInput(BaseModel):
    """提取键值对工具输入"""
    lines: List[str] = Field(description="文件行列表")


class ExtractTabularStructureInput(BaseModel):
    """提取表格结构工具输入"""
    lines: List[str] = Field(description="文件行列表")


class ExtractHierarchicalStructureInput(BaseModel):
    """提取层次结构工具输入"""
    lines: List[str] = Field(description="文件行列表")


class AnalyzeSectionsInput(BaseModel):
    """分析区块工具输入"""
    lines: List[str] = Field(description="文件行列表")


class GenerateCodeTemplateInput(BaseModel):
    """生成代码模板工具输入"""
    file_analysis: Dict[str, Any] = Field(description="文件分析结果")
    pattern_info: Dict[str, Any] = Field(description="模式信息")


class ValidateGeneratedCodeInput(BaseModel):
    """验证生成代码工具输入"""
    code: str = Field(description="要验证的Python代码")
    test_file_path: Optional[str] = Field(default=None, description="测试文件路径")


class ExecuteAndValidateInput(BaseModel):
    """执行并验证代码工具输入"""
    code: str = Field(description="要执行的Python代码")
    test_file_path: Optional[str] = Field(default=None, description="测试文件路径")
    timeout: int = Field(default=30, description="执行超时时间（秒）")


class ClassifyFileFormatInput(BaseModel):
    """分类文件格式工具输入"""
    file_path: str = Field(description="文件路径")


def _classify_file_format_wrapper(file_path: str) -> Dict[str, Any]:
    """包装classify_file_format，将元组转换为字典"""
    format_type, confidence = classify_file_format(file_path)
    return {
        "format_type": format_type,
        "confidence": confidence
    }


# ==================== 工具定义 ====================

def create_analyzer_tools() -> List[StructuredTool]:
    """创建AnalyzerAgent使用的工具列表"""
    return [
        StructuredTool.from_function(
            func=analyze_file_structure,
            name="analyze_file_structure",
            description="分析日志文件的结构，包括总行数、分隔符、模式特征、采样行等。返回文件分析结果字典。",
            args_schema=AnalyzeFileStructureInput,
        ),
        StructuredTool.from_function(
            func=_classify_file_format_wrapper,
            name="classify_file_format",
            description="使用确定性方法分类文件格式（tabular/key_value/description/mixed）。返回包含format_type和confidence的字典。",
            args_schema=ClassifyFileFormatInput,
        ),
        StructuredTool.from_function(
            func=detect_pattern_type,
            name="detect_pattern_type",
            description="检测文件行的模式类型（key_value/tabular/descriptive/hierarchical/mixed）。输入文件行列表，返回模式类型字符串。",
            args_schema=DetectPatternTypeInput,
        ),
        StructuredTool.from_function(
            func=extract_key_value_pairs,
            name="extract_key_value_pairs",
            description="从文件行中提取键值对样本。输入文件行列表，返回键值对字典列表。",
            args_schema=ExtractKeyValuePairsInput,
        ),
        StructuredTool.from_function(
            func=extract_tabular_structure,
            name="extract_tabular_structure",
            description="从文件行中提取表格结构信息。输入文件行列表，返回表格结构字典。",
            args_schema=ExtractTabularStructureInput,
        ),
        StructuredTool.from_function(
            func=extract_hierarchical_structure,
            name="extract_hierarchical_structure",
            description="从文件行中提取层次结构信息。输入文件行列表，返回层次结构字典。",
            args_schema=ExtractHierarchicalStructureInput,
        ),
        StructuredTool.from_function(
            func=analyze_sections,
            name="analyze_sections",
            description="分析文件中的区块信息，识别分隔符行和区块标题。输入文件行列表，返回区块信息列表。",
            args_schema=AnalyzeSectionsInput,
        ),
        StructuredTool.from_function(
            func=generate_analysis_summary,
            name="generate_analysis_summary",
            description="生成文件分析的文本摘要。输入文件分析结果，返回摘要字符串。",
        ),
    ]


def create_router_tools() -> List[StructuredTool]:
    """创建RouterAgent使用的工具列表"""
    return [
        StructuredTool.from_function(
            func=_classify_file_format_wrapper,
            name="classify_file_format",
            description="使用确定性方法分类文件格式（tabular/key_value/description/mixed）。这是最优先使用的工具，具有高准确性和确定性。返回包含format_type和confidence的字典。",
            args_schema=ClassifyFileFormatInput,
        ),
        StructuredTool.from_function(
            func=analyze_file_structure,
            name="analyze_file_structure",
            description="分析日志文件的结构，获取文件基本信息。当需要重新分析文件时使用。",
            args_schema=AnalyzeFileStructureInput,
        ),
        StructuredTool.from_function(
            func=detect_pattern_type,
            name="detect_pattern_type",
            description="检测文件行的模式类型。当工具检测失败时作为备用方法。",
            args_schema=DetectPatternTypeInput,
        ),
    ]


def create_code_generator_tools() -> List[StructuredTool]:
    """创建代码生成Agent（KVAgent/TabularAgent/DescriptionAgent）使用的工具列表"""
    return [
        StructuredTool.from_function(
            func=generate_code_template,
            name="generate_code_template",
            description="根据文件分析结果和模式信息生成Python代码模板。这是代码生成的基础，会生成包含基本结构的代码框架。",
            args_schema=GenerateCodeTemplateInput,
        ),
        StructuredTool.from_function(
            func=validate_generated_code,
            name="validate_generated_code",
            description="验证生成的Python代码的语法和基本结构。在代码生成后可以调用此工具进行初步验证。",
            args_schema=ValidateGeneratedCodeInput,
        ),
        StructuredTool.from_function(
            func=execute_and_validate,
            name="execute_and_validate",
            description="执行Python代码并验证输出。会捕获stdout/stderr，检查JSON输出格式，返回详细的验证结果。",
            args_schema=ExecuteAndValidateInput,
        ),
    ]


def create_validator_tools() -> List[StructuredTool]:
    """创建ValidatorAgent使用的工具列表"""
    return [
        StructuredTool.from_function(
            func=execute_and_validate,
            name="execute_and_validate",
            description="执行Python代码并验证输出。这是验证的核心工具，会：1)检查语法 2)执行代码 3)验证JSON输出 4)返回详细错误信息。",
            args_schema=ExecuteAndValidateInput,
        ),
        StructuredTool.from_function(
            func=validate_generated_code,
            name="validate_generated_code",
            description="验证生成的Python代码的语法和基本结构。用于快速语法检查。",
            args_schema=ValidateGeneratedCodeInput,
        ),
    ]


def create_all_tools() -> List[StructuredTool]:
    """创建所有可用工具的列表"""
    tools = []
    tools.extend(create_analyzer_tools())
    tools.extend(create_router_tools())
    tools.extend(create_code_generator_tools())
    tools.extend(create_validator_tools())
    # 去重（基于工具名称）
    seen = set()
    unique_tools = []
    for tool in tools:
        if tool.name not in seen:
            seen.add(tool.name)
            unique_tools.append(tool)
    return unique_tools

