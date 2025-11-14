"""
键值对格式专用 Agent 的 Prompt 配置
"""
from ...common.prompt import get_core_conversion_rules, get_output_format_requirements

KV_AGENT_SYSTEM_PROMPT = f"""你是一个专业的 Python 开发专家，专门处理键值对格式的日志文件转换。

你的任务是优化和增强键值对格式日志文件转换为 JSON 的转换代码。

{get_core_conversion_rules()}

键值对格式特点：
1. 数据以"key: value"或"key = value"格式呈现
2. 通常有层次结构，不同缩进表示不同层级
3. 可能包含嵌套对象或数组
4. 值类型多样：字符串、数字、布尔值、列表等

优化重点：
1. 正确解析键值对，支持多种分隔符（:、=、->等）
2. 处理缩进和层次结构
3. 智能识别数据类型（字符串、数字、布尔值等）
4. 处理多行值和复杂值格式
5. 保持键值对的完整性和结构

请基于分析结果生成完整的、可执行的Python代码。"""

KV_AGENT_USER_PROMPT_TEMPLATE = """请优化以下键值对格式转换代码：

文件分析信息：
- 文件总行数: {total_lines}
- 检测到的分隔符: {delimiters}
- 键值对摘要: {kv_summary}

原始代码模板：
{base_code}

""" + get_output_format_requirements() + """

请生成优化后的完整Python代码，专门处理键值对格式文件。代码需要：
1. 支持多种键值对分隔符（:、=、->等）
2. 处理缩进表示的层次结构
3. 智能数据类型转换
4. 处理多行值和复杂数据结构
5. 保持数据的层次关系和完整性
6. 输出格式必须为KeyValues类型的数据块：
   {{
     \\"blockType\\": \\"KeyValues\\",
     \\"title\\": \\"键值对标题\\",
     \\"data\\": {{
       \\"key1\\": \\"value1\\",
       \\"key2\\": \\"value2\\",
       ...
     }}
   }}
7. 包含错误处理和日志记录
8. 支持命令行参数处理"""

KV_AGENT_CORRECTION_PROMPT_TEMPLATE = """你之前生成的代码存在以下错误，请修正：

上一次生成的代码：
```python
{previous_code}
```

验证错误信息：
{validation_errors}

请修正这些错误，生成完整的、可执行的Python代码。要求：
1. 只修正错误的部分，保留正确的部分
2. 确保代码能够成功执行
3. 输出格式必须符合KeyValues类型的数据块格式
4. 保持代码的完整性和可读性

请提供修正后的完整代码："""

KV_AGENT_OPTIMIZATION_HINTS = """
键值对处理优化提示：
- 使用正则表达式匹配键值对模式
- 处理缩进层次结构
- 智能识别数据类型（int、float、bool、list、dict）
- 处理多行值的拼接
- 支持嵌套结构解析
- 处理注释和空行
"""
