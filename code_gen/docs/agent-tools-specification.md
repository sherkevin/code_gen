# Agent工具使用规范

## 1. 概述

本文档说明每个Agent使用的LangChain Tool机制，以及每个Agent可以调用的工具列表。

### 1.1 Tool机制

系统使用LangChain的Tool机制，将工具函数包装为`StructuredTool`，并通过`bind_tools()`绑定到LLM，使LLM能够自主选择调用工具。

### 1.2 工具调用流程

1. **工具定义**: 在`core/tools/tool_wrapper.py`中定义工具
2. **工具绑定**: Agent初始化时通过`llm.bind_tools(tools)`绑定工具
3. **工具调用**: LLM在对话过程中可以自主选择调用工具
4. **结果处理**: Agent处理工具调用结果，继续对话

## 2. AnalyzerAgent工具

### 2.1 工具列表

AnalyzerAgent可以使用以下8个工具：

| 工具名称 | 功能描述 | 输入参数 | 返回类型 |
|---------|---------|---------|---------|
| `analyze_file_structure` | 分析日志文件的结构，包括总行数、分隔符、模式特征、采样行等 | `file_path: str` | `Dict[str, Any]` |
| `classify_file_format` | 使用确定性方法分类文件格式（tabular/key_value/description/mixed） | `file_path: str` | `Dict[str, Any]` (包含format_type和confidence) |
| `detect_pattern_type` | 检测文件行的模式类型（key_value/tabular/descriptive/hierarchical/mixed） | `lines: List[str]` | `str` |
| `extract_key_value_pairs` | 从文件行中提取键值对样本 | `lines: List[str]` | `List[Dict[str, str]]` |
| `extract_tabular_structure` | 从文件行中提取表格结构信息 | `lines: List[str]` | `Dict[str, Any]` |
| `extract_hierarchical_structure` | 从文件行中提取层次结构信息 | `lines: List[str]` | `Dict[str, Any]` |
| `analyze_sections` | 分析文件中的区块信息，识别分隔符行和区块标题 | `lines: List[str]` | `List[Dict[str, Any]]` |
| `generate_analysis_summary` | 生成文件分析的文本摘要 | `file_analysis: Dict[str, Any]` | `str` |

### 2.2 使用场景

- **文件结构分析**: 使用`analyze_file_structure`获取文件基本信息
- **格式分类**: 使用`classify_file_format`进行确定性格式检测
- **模式检测**: 使用`detect_pattern_type`检测数据模式
- **样本提取**: 使用`extract_key_value_pairs`、`extract_tabular_structure`等提取样本数据
- **区块分析**: 使用`analyze_sections`识别文件区块结构

### 2.3 工具调用示例

```python
# AnalyzerAgent初始化时绑定工具
analyzer = AnalyzerAgent(llm)
# 内部会调用: llm.bind_tools(create_analyzer_tools())

# LLM在分析过程中可以调用工具
# 例如：如果需要重新分析文件结构
# LLM会调用: analyze_file_structure(file_path="data/example.rpt")
```

## 3. RouterAgent工具

### 3.1 工具列表

RouterAgent可以使用以下3个工具：

| 工具名称 | 功能描述 | 输入参数 | 返回类型 |
|---------|---------|---------|---------|
| `classify_file_format` | 使用确定性方法分类文件格式（最优先使用的工具，具有高准确性和确定性） | `file_path: str` | `Dict[str, Any]` (包含format_type和confidence) |
| `analyze_file_structure` | 分析日志文件的结构，获取文件基本信息（当需要重新分析文件时使用） | `file_path: str` | `Dict[str, Any]` |
| `detect_pattern_type` | 检测文件行的模式类型（当工具检测失败时作为备用方法） | `lines: List[str]` | `str` |

### 3.2 使用场景

- **格式路由**: 优先使用`classify_file_format`进行确定性格式检测
- **文件分析**: 当需要重新分析文件时使用`analyze_file_structure`
- **备用检测**: 当工具检测失败时使用`detect_pattern_type`作为备用方法

### 3.3 工具调用优先级

1. **第一优先级**: `classify_file_format` - 确定性方法，置信度>0.6时直接使用
2. **第二优先级**: 使用分析结果中的`pattern_info`
3. **第三优先级**: `detect_pattern_type` - 快速格式检测
4. **最后备用**: LLM深度分析（仅在不确定时）

## 4. CodeGeneratorAgent工具（KVAgent/TabularAgent/DescriptionAgent）

### 4.1 工具列表

代码生成Agent可以使用以下3个工具：

| 工具名称 | 功能描述 | 输入参数 | 返回类型 |
|---------|---------|---------|---------|
| `generate_code_template` | 根据文件分析结果和模式信息生成Python代码模板（代码生成的基础） | `file_analysis: Dict[str, Any]`, `pattern_info: Dict[str, Any]` | `str` (Python代码) |
| `validate_generated_code` | 验证生成的Python代码的语法和基本结构（在代码生成后可以调用此工具进行初步验证） | `code: str`, `test_file_path: Optional[str]` | `Dict[str, Any]` |
| `execute_and_validate` | 执行Python代码并验证输出（会捕获stdout/stderr，检查JSON输出格式） | `code: str`, `test_file_path: Optional[str]`, `timeout: int` | `Dict[str, Any]` |

### 4.2 使用场景

- **代码生成**: 使用`generate_code_template`生成基础代码模板
- **语法验证**: 使用`validate_generated_code`进行快速语法检查
- **执行验证**: 使用`execute_and_validate`执行代码并验证输出

### 4.3 工具调用流程

1. **生成模板**: 调用`generate_code_template`生成基础代码
2. **LLM优化**: LLM基于模板进行优化
3. **验证代码**: 可选调用`validate_generated_code`或`execute_and_validate`验证代码

## 5. ValidatorAgent工具

### 5.1 工具列表

ValidatorAgent可以使用以下2个工具：

| 工具名称 | 功能描述 | 输入参数 | 返回类型 |
|---------|---------|---------|---------|
| `execute_and_validate` | 执行Python代码并验证输出（验证的核心工具） | `code: str`, `test_file_path: Optional[str]`, `timeout: int` | `Dict[str, Any]` |
| `validate_generated_code` | 验证生成的Python代码的语法和基本结构（用于快速语法检查） | `code: str`, `test_file_path: Optional[str]` | `Dict[str, Any]` |

### 5.2 验证流程

`execute_and_validate`会执行以下验证步骤：

1. **语法验证**: 检查Python语法是否正确
2. **执行验证**: 在沙箱中执行代码，捕获stdout/stderr
3. **JSON验证**: 检查stdout中的JSON输出格式
4. **结构检查**: 验证代码结构（是否有main函数、argparse等）

### 5.3 返回结果

```python
{
    "overall_valid": bool,      # 总体验证结果
    "syntax_valid": bool,       # 语法是否有效
    "execution_success": bool,  # 执行是否成功
    "json_valid": bool,         # JSON输出是否有效
    "errors": List[str],        # 错误列表
    "stdout": str,              # 标准输出
    "stderr": str,              # 标准错误
    ...
}
```

## 6. 工具调用机制

### 6.1 工具绑定

```python
from langchain_core.tools import StructuredTool
from ..tools import create_analyzer_tools

# 创建工具列表
tools = create_analyzer_tools()

# 绑定工具到LLM
llm_with_tools = llm.bind_tools(tools)
```

### 6.2 工具调用处理

```python
# LLM调用工具
response = llm_with_tools.invoke(messages)

# 检查是否有工具调用
tool_calls = getattr(response, 'tool_calls', []) or []

# 执行工具调用
for tool_call in tool_calls:
    tool_name = tool_call.get("name", "")
    tool_args = tool_call.get("args", {})
    
    # 调用工具
    tool_result = tool_map[tool_name].invoke(tool_args)
    
    # 添加工具消息
    messages.append(ToolMessage(
        content=str(tool_result),
        tool_call_id=tool_call.get("id", "")
    ))

# 继续对话
messages.append(response)
response = llm_with_tools.invoke(messages)
```

### 6.3 工具调用限制

- **最大迭代次数**: 每个Agent最多进行5次工具调用迭代
- **错误处理**: 工具调用失败时会记录错误，但不中断流程
- **工具选择**: LLM自主选择调用哪些工具，Agent不强制

## 7. 工具定义位置

### 7.1 工具包装模块

**文件**: `src/log_parser_agent/core/tools/tool_wrapper.py`

**功能**:
- 定义工具输入模型（Pydantic BaseModel）
- 将工具函数包装为`StructuredTool`
- 为每个Agent创建工具列表

### 7.2 工具函数模块

**文件**: `src/log_parser_agent/core/tools/`

**模块**:
- `file_analyzer.py`: 文件分析工具
- `pattern_detector.py`: 模式检测工具
- `table_detector.py`: 表格检测工具
- `code_generator.py`: 代码生成工具
- `code_validator.py`: 代码验证工具

## 8. 最佳实践

### 8.1 工具选择

- **优先使用确定性工具**: 如`classify_file_format`，具有高准确性和稳定性
- **合理使用LLM工具**: 在需要灵活判断时让LLM自主选择工具
- **避免重复调用**: 工具调用有成本，避免不必要的重复调用

### 8.2 错误处理

- **工具调用失败**: 记录错误但不中断流程，使用备用方法
- **工具结果验证**: 验证工具返回结果的格式和有效性
- **超时处理**: 设置合理的超时时间，避免长时间等待

### 8.3 性能优化

- **工具缓存**: 对于相同输入的工具调用，可以考虑缓存结果
- **批量调用**: 如果可能，批量调用工具而不是逐个调用
- **工具选择**: 让LLM根据上下文选择最合适的工具

## 9. 更新日志

- **2025-11-17**: 初始版本，定义所有Agent的工具使用规范

