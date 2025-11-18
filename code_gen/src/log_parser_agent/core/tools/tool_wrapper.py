"""
工具包装模块：将现有工具函数包装为LangChain Tool
"""
from typing import List, Optional, Dict, Any
from langchain_core.tools import StructuredTool, tool
from pydantic import BaseModel, Field

# 导入原始函数（使用别名避免名称冲突）
from .file_analyzer import analyze_file_structure as _analyze_file_structure_orig, generate_analysis_summary as _generate_analysis_summary_orig
from .pattern_detector import (
    detect_pattern_type as _detect_pattern_type_orig,
    extract_key_value_pairs as _extract_key_value_pairs_orig,
    extract_tabular_structure as _extract_tabular_structure_orig,
    extract_hierarchical_structure as _extract_hierarchical_structure_orig,
    analyze_sections as _analyze_sections_orig,
)
from .code_generator import generate_code_template as _generate_code_template_orig
from .code_validator import validate_generated_code as _validate_generated_code_orig, execute_and_validate as _execute_and_validate_orig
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


# ==================== 使用@tool装饰器注册工具 ====================

@tool(args_schema=AnalyzeFileStructureInput)
def analyze_file_structure(file_path: str, sample_lines: Optional[int] = None) -> Dict[str, Any]:
    """分析日志文件的结构，包括总行数、分隔符、模式特征、采样行等。返回文件分析结果字典。"""
    return _analyze_file_structure_orig(file_path, sample_lines)


@tool(args_schema=ClassifyFileFormatInput)
def classify_file_format(file_path: str) -> Dict[str, Any]:
    """使用确定性方法分类文件格式（tabular/key_value/description/mixed）。返回包含format_type和confidence的字典。"""
    return _classify_file_format_wrapper(file_path)


@tool(args_schema=DetectPatternTypeInput)
def detect_pattern_type(lines: List[str]) -> str:
    """检测文件行的模式类型（key_value/tabular/descriptive/hierarchical/mixed）。输入文件行列表，返回模式类型字符串。"""
    return _detect_pattern_type_orig(lines)


@tool(args_schema=ExtractKeyValuePairsInput)
def extract_key_value_pairs(lines: List[str]) -> List[Dict[str, str]]:
    """从文件行中提取键值对样本。输入文件行列表，返回键值对字典列表。"""
    return _extract_key_value_pairs_orig(lines)


@tool(args_schema=ExtractTabularStructureInput)
def extract_tabular_structure(lines: List[str]) -> Optional[Dict[str, Any]]:
    """从文件行中提取表格结构信息。输入文件行列表，返回表格结构字典。"""
    return _extract_tabular_structure_orig(lines)


@tool(args_schema=ExtractHierarchicalStructureInput)
def extract_hierarchical_structure(lines: List[str]) -> List[Dict[str, Any]]:
    """从文件行中提取层次结构信息。输入文件行列表，返回层次结构字典。"""
    return _extract_hierarchical_structure_orig(lines)


@tool(args_schema=AnalyzeSectionsInput)
def analyze_sections(lines: List[str]) -> List[Dict[str, Any]]:
    """分析文件中的区块信息，识别分隔符行和区块标题。输入文件行列表，返回区块信息列表。"""
    return _analyze_sections_orig(lines)


@tool
def generate_analysis_summary(file_analysis: Dict[str, Any]) -> str:
    """生成文件分析的文本摘要。输入文件分析结果，返回摘要字符串。"""
    return _generate_analysis_summary_orig(file_analysis)


# ==================== 工具列表创建函数 ====================

def create_analyzer_tools() -> List[StructuredTool]:
    """创建AnalyzerAgent使用的工具列表"""
    return [
        analyze_file_structure,
        classify_file_format,
        detect_pattern_type,
        extract_key_value_pairs,
        extract_tabular_structure,
        extract_hierarchical_structure,
        analyze_sections,
        generate_analysis_summary,
    ]


def create_router_tools() -> List[StructuredTool]:
    """创建路由工具列表（已合并到AnalyzerAgent）"""
    return [
        classify_file_format,
        analyze_file_structure,
        detect_pattern_type,
    ]


@tool(args_schema=GenerateCodeTemplateInput)
def generate_code_template(file_analysis: Dict[str, Any], pattern_info: Dict[str, Any]) -> str:
    """根据文件分析结果和模式信息生成Python代码模板。这是代码生成的基础，会生成包含基本结构的代码框架。"""
    return _generate_code_template_orig(file_analysis, pattern_info)


@tool(args_schema=ValidateGeneratedCodeInput)
def validate_generated_code(code: str, test_file_path: Optional[str] = None) -> Dict[str, Any]:
    """验证生成的Python代码的语法和基本结构。在代码生成后可以调用此工具进行初步验证。"""
    return _validate_generated_code_orig(code, test_file_path)


@tool(args_schema=ExecuteAndValidateInput)
def execute_and_validate(code: str, test_file_path: Optional[str] = None, timeout: int = 30) -> Dict[str, Any]:
    """执行Python代码并验证输出。会捕获stdout/stderr，检查JSON输出格式，返回详细的验证结果。"""
    return _execute_and_validate_orig(code, test_file_path, timeout)


def create_code_generator_tools() -> List[StructuredTool]:
    """创建代码生成Agent（KVAgent/TabularAgent/DescriptionAgent）使用的工具列表"""
    return [
        generate_code_template,
        validate_generated_code,
        execute_and_validate,
    ]


def create_validator_tools() -> List[StructuredTool]:
    """创建ValidatorAgent使用的工具列表"""
    return [
        execute_and_validate,
        validate_generated_code,
    ]


def create_all_tools() -> List[StructuredTool]:
    """创建所有可用工具的列表"""
    tools = []
    tools.extend(create_analyzer_tools())  # 已包含路由工具（router功能已合并到analyzer）
    # create_router_tools() 的工具已包含在 create_analyzer_tools() 中，无需重复添加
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

