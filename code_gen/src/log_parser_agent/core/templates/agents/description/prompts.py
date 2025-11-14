"""
描述性格式专用 Agent 的 Prompt 配置
"""
from ...common.prompt import get_core_conversion_rules, get_output_format_requirements

DESCRIPTION_AGENT_SYSTEM_PROMPT = f"""你是一个专业的 Python 开发专家，专门处理描述性文本格式的日志文件转换。

你的任务是优化和增强描述性文本格式日志文件转换为 JSON 的转换代码。

{get_core_conversion_rules()}

描述性文本格式特点：
1. 主要包含自然语言描述、句子和段落
2. 可能包含少量结构化信息（如标题、列表等）
3. 信息密度较低，需要提取关键实体和关系
4. 可能包含时间信息、状态描述、错误信息等

优化重点：
1. 识别和提取关键信息实体（时间、状态、数值等）
2. 处理多行文本和段落结构
3. 保持原文的完整性和可读性
4. 智能分段和分类存储
5. 处理特殊格式（如列表、编号等）

请基于分析结果生成完整的、可执行的Python代码。"""

DESCRIPTION_AGENT_USER_PROMPT_TEMPLATE = """请优化以下描述性格式转换代码：

文件分析信息：
- 文件总行数: {total_lines}
- 检测到的分隔符: {delimiters}
- 描述性摘要: {description_summary}

原始代码模板：
{base_code}

""" + get_output_format_requirements() + """

请生成优化后的完整Python代码，专门处理描述性文本格式文件。代码需要：
1. 识别关键信息实体（时间、状态、数值等）
2. 保持文本的段落结构和可读性
3. 智能分段和分类存储
4. 处理列表、编号等特殊格式
5. 提取结构化信息同时保留原文
6. 输出格式必须为DescriptiveText类型的数据块：
   {{
     \\"blockType\\": \\"DescriptiveText\\",
     \\"text\\": \\"完整的描述性文本内容\\"
   }}
7. 包含错误处理和日志记录
8. 支持命令行参数处理"""

DESCRIPTION_AGENT_CORRECTION_PROMPT_TEMPLATE = """你之前生成的代码存在以下错误，请修正：

上一次生成的代码：
```python
{previous_code}
```

验证错误信息：
{validation_errors}

请修正这些错误，生成完整的、可执行的Python代码。要求：
1. 只修正错误的部分，保留正确的部分
2. 确保代码能够成功执行
3. 输出格式必须符合DescriptiveText类型的数据块格式
4. 保持代码的完整性和可读性

请提供修正后的完整代码："""

DESCRIPTION_AGENT_OPTIMIZATION_HINTS = """
描述性文本处理优化提示：
- 使用NLP技术提取实体和关系
- 保持原文的完整性和可读性
- 智能分段和分类
- 处理列表和编号格式
- 提取时间戳和状态信息
- 处理多语言文本
- 支持元数据提取
"""
