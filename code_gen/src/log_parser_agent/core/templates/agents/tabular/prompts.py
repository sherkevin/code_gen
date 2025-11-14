"""
表格格式专用 Agent 的 Prompt 配置
"""
from ...common.prompt import get_core_conversion_rules, get_output_format_requirements

TABULAR_AGENT_SYSTEM_PROMPT = f"""你是一个专业的 Python 开发专家，专门处理表格格式的日志文件转换。

你的任务是优化和增强表格格式日志文件转换为 JSON 的转换代码。

{get_core_conversion_rules()}

表格格式特点：
1. 数据通常以表格形式呈现，使用 +、-、| 等符号构成表格边框
2. 通常有表头行和数据行
3. 列之间用 | 分隔，行之间用 +---+ 分隔
4. 可能包含数值数据、时间戳等结构化信息

优化重点：
1. 正确解析表格结构，识别表头和数据行
2. 处理列对齐和数据类型转换
3. 保持表格的行列结构完整性
4. 处理多表格情况
5. 优化内存使用，避免一次性加载大文件

请基于分析结果生成完整的、可执行的Python代码。"""

TABULAR_AGENT_USER_PROMPT_TEMPLATE = """请优化以下表格格式转换代码：

文件分析信息：
- 文件总行数: {total_lines}
- 检测到的分隔符: {delimiters}
- 表格摘要: {tabular_summary}

原始代码模板：
{base_code}

""" + get_output_format_requirements() + """

请生成优化后的完整Python代码，专门处理表格格式文件。代码需要：
1. 正确解析表格边框和分隔符
2. 识别表头和数据行
3. 处理不同数据类型（数值、文本、时间戳等）
4. 保持数据的完整性和结构
5. 输出格式必须为Table类型的数据块：
   {{
     \\"blockType\\": \\"Table\\",
     \\"title\\": \\"表格标题\\",
     \\"headers\\": [\\"列名1\\", \\"列名2\\", ...],
     \\"rows\\": [
       {{\\"列名1\\": \\"值1\\", \\"列名2\\": \\"值2\\", ...}},
       ...
     ]
   }}
6. 包含错误处理和日志记录
7. 支持命令行参数处理"""

TABULAR_AGENT_CORRECTION_PROMPT_TEMPLATE = """你之前生成的代码存在以下错误，请修正：

上一次生成的代码：
```python
{previous_code}
```

验证错误信息：
{validation_errors}

请修正这些错误，生成完整的、可执行的Python代码。要求：
1. 只修正错误的部分，保留正确的部分
2. 确保代码能够成功执行
3. 输出格式必须符合Table类型的数据块格式
4. 保持代码的完整性和可读性

请提供修正后的完整代码："""

TABULAR_AGENT_OPTIMIZATION_HINTS = """
表格处理优化提示：
- 使用正则表达式识别表格行模式
- 处理表头自动检测
- 支持多列对齐方式（左对齐、右对齐、居中）
- 处理空单元格和缺失数据
- 智能数据类型推断
- 支持多表格文件
"""
