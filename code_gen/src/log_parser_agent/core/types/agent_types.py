"""
Agent输入输出数据类型定义
使用Pydantic提供类型安全和数据验证
"""

from enum import Enum
from typing import Dict, List, Any, Optional, Union
from pydantic import BaseModel, Field


class DataFormat(str, Enum):
    """支持的数据格式类型"""
    KEY_VALUE = "key_value"
    TABULAR = "tabular"
    DESCRIPTIVE = "descriptive"
    MIXED = "mixed"


class ValidationStatus(str, Enum):
    """验证状态"""
    SUCCESS = "success"
    FAILED = "failed"
    PARTIAL = "partial"


class FileAnalysis(BaseModel):
    """文件分析结果"""
    file_path: str = Field(..., description="文件路径")
    total_lines: int = Field(..., description="总行数")
    encoding: str = Field(default="utf-8", description="文件编码")
    delimiters: List[str] = Field(default_factory=list, description="检测到的分隔符")
    sample_lines: List[str] = Field(default_factory=list, description="采样行")
    has_headers: bool = Field(default=False, description="是否包含表头")
    estimated_format: DataFormat = Field(..., description="预估数据格式")


class PatternInfo(BaseModel):
    """模式分析信息"""
    pattern_type: str = Field(..., description="模式类型（key_value/tabular/descriptive/hierarchical/mixed）")
    format_type: Optional[DataFormat] = Field(default=None, description="数据格式类型（可选，用于兼容）")
    confidence: float = Field(default=0.0, ge=0.0, le=1.0, description="置信度")
    key_value_pairs: List[Dict[str, Any]] = Field(default_factory=list, description="键值对样本")
    tabular_info: Optional[Dict[str, Any]] = Field(default=None, description="表格信息（当pattern_type为tabular时）")
    hierarchical_info: Optional[Dict[str, Any]] = Field(default=None, description="层次结构信息（当pattern_type为hierarchical时）")
    sections: List[Dict[str, Any]] = Field(default_factory=list, description="区块信息")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="额外元数据")


class LLMAnalysis(BaseModel):
    """LLM分析结果"""
    analysis: Optional[str] = Field(default=None, description="LLM分析内容（JSON字符串或文本）")
    success: bool = Field(default=True, description="LLM分析是否成功")
    error: Optional[str] = Field(default=None, description="LLM分析错误信息")


class AnalysisSummary(BaseModel):
    """分析摘要"""
    summary: str = Field(..., description="分析摘要文本")


class AnalyzerOutput(BaseModel):
    """分析器输出"""
    file_analysis: Dict[str, Any] = Field(..., description="文件分析结果（字典格式，兼容实际代码）")
    pattern_info: Dict[str, Any] = Field(..., description="模式分析信息（字典格式，兼容实际代码）")
    llm_analysis: Optional[Dict[str, Any]] = Field(default=None, description="LLM分析结果")
    summary: Optional[str] = Field(default=None, description="分析摘要")
    processing_time: Optional[float] = Field(default=None, description="处理时间(秒)")
    success: Optional[bool] = Field(default=True, description="分析是否成功")
    error_message: Optional[str] = Field(default=None, description="错误信息")


class AnalyzerInput(BaseModel):
    """分析器输入"""
    file_path: str = Field(..., description="要分析的文件路径")


class RouteResult(BaseModel):
    """路由结果"""
    format_type: str = Field(..., description="确定的数据格式（tabular/key_value/description/unknown）")
    agent_type: str = Field(..., description="推荐的Agent类型名称（tabular_agent/kv_agent/description_agent/general_agent）")
    confidence: float = Field(..., ge=0.0, le=1.0, description="置信度")
    file_analysis: Optional[Dict[str, Any]] = Field(default=None, description="文件分析结果")
    based_on_tool: Optional[bool] = Field(default=None, description="是否基于工具检测")
    based_on_analysis: Optional[bool] = Field(default=None, description="是否基于分析结果")
    reasoning: Optional[str] = Field(default=None, description="路由决策理由")
    fallback_options: List[str] = Field(default_factory=list, description="备选Agent列表")


class RouterOutput(BaseModel):
    """路由器输出（兼容实际代码返回格式）"""
    format_type: str = Field(..., description="确定的数据格式")
    agent_type: str = Field(..., description="推荐的Agent类型")
    file_analysis: Dict[str, Any] = Field(..., description="文件分析结果")
    confidence: float = Field(..., ge=0.0, le=1.0, description="置信度")
    based_on_tool: Optional[bool] = Field(default=None, description="是否基于工具检测")
    based_on_analysis: Optional[bool] = Field(default=None, description="是否基于分析结果")
    processing_time: Optional[float] = Field(default=None, description="处理时间(秒)")
    success: Optional[bool] = Field(default=True, description="路由是否成功")
    error_message: Optional[str] = Field(default=None, description="错误信息")


class RouterInput(BaseModel):
    """路由器输入（兼容实际代码参数格式）"""
    file_path: str = Field(..., description="文件路径")
    analysis_result: Optional[Dict[str, Any]] = Field(default=None, description="分析结果（字典格式，可选）")


class ValidationError(BaseModel):
    """验证错误信息"""
    line_number: Optional[int] = Field(default=None, description="错误行号")
    error_type: str = Field(..., description="错误类型")
    message: str = Field(..., description="错误消息")
    severity: str = Field(default="error", description="严重程度")


class ValidationResult(BaseModel):
    """验证结果（兼容实际代码返回格式）"""
    overall_valid: bool = Field(default=False, description="总体验证结果")
    syntax_valid: bool = Field(default=False, description="语法是否有效")
    execution_success: bool = Field(default=False, description="执行是否成功")
    json_valid: bool = Field(default=False, description="JSON输出是否有效")
    errors: Union[List[str], List[ValidationError]] = Field(default_factory=list, description="错误列表（字符串列表或ValidationError对象列表）")
    partial_success: bool = Field(default=False, description="是否有部分成功")
    successful_blocks: List[str] = Field(default_factory=list, description="成功解析的块类型")
    stdout: str = Field(default="", description="标准输出")
    stderr: str = Field(default="", description="标准错误")
    execution_time: Optional[float] = Field(default=None, description="执行时间(秒)")
    structure_check: Optional[Dict[str, Any]] = Field(default=None, description="结构检查结果")
    warnings: Optional[List[str]] = Field(default=None, description="警告列表")
    status: Optional[ValidationStatus] = Field(default=None, description="验证状态（可选，用于向后兼容）")


class ValidatorOutput(BaseModel):
    """验证器输出（兼容实际代码返回格式）"""
    overall_valid: bool = Field(default=False, description="总体验证结果")
    syntax_valid: bool = Field(default=False, description="语法是否有效")
    execution_success: bool = Field(default=False, description="执行是否成功")
    json_valid: bool = Field(default=False, description="JSON输出是否有效")
    errors: List[str] = Field(default_factory=list, description="错误列表（字符串格式）")
    partial_success: bool = Field(default=False, description="是否有部分成功")
    successful_blocks: List[str] = Field(default_factory=list, description="成功解析的块类型")
    stdout: str = Field(default="", description="标准输出")
    stderr: str = Field(default="", description="标准错误")
    structure_check: Optional[Dict[str, Any]] = Field(default=None, description="结构检查结果")
    warnings: Optional[List[str]] = Field(default=None, description="警告列表")
    processing_time: Optional[float] = Field(default=None, description="处理时间(秒)")


class ValidatorInput(BaseModel):
    """验证器输入"""
    code: str = Field(..., description="要验证的Python代码")
    test_file_path: str = Field(..., description="测试文件路径")


class CodeGenerationRequest(BaseModel):
    """代码生成请求"""
    validation_errors: Optional[Union[List[str], List[ValidationError]]] = Field(default=None, description="验证错误列表（字符串列表或ValidationError对象列表）")
    previous_code: Optional[str] = Field(default=None, description="之前的代码")
    max_attempts: int = Field(default=3, description="最大尝试次数")
    optimization_level: str = Field(default="standard", description="优化级别")


class CodeGeneratorOutput(BaseModel):
    """代码生成器输出"""
    generated_code: str = Field(..., description="生成的Python代码")
    code_length: Optional[int] = Field(default=None, description="代码长度")
    generation_time: Optional[float] = Field(default=None, description="生成时间(秒)")
    success: Optional[bool] = Field(default=True, description="生成是否成功")
    error_message: Optional[str] = Field(default=None, description="错误信息")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="生成元数据")


class CodeGeneratorInput(BaseModel):
    """代码生成器输入（兼容实际代码参数格式）"""
    analysis_result: Dict[str, Any] = Field(..., description="分析结果（字典格式，包含file_analysis和pattern_info）")
    validation_errors: Optional[Union[List[str], List[Dict[str, Any]]]] = Field(default=None, description="验证错误列表（用于修正模式）")
    previous_code: Optional[str] = Field(default=None, description="之前的代码（用于修正模式）")
