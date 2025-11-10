"""
代码生成 Agent：基于分析结果生成完整 Python 脚本
"""
from typing import Dict, Any
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseChatModel

from ..tools import generate_code_template
from ..memory import ConversationMemory


class GeneratorAgent:
    """代码生成 Agent"""
    
    def __init__(self, llm: BaseChatModel, memory: ConversationMemory = None):
        """
        初始化代码生成 Agent
        
        Args:
            llm: 语言模型实例
            memory: 记忆系统实例
        """
        self.llm = llm
        self.memory = memory
    
    def generate(self, analysis_result: Dict[str, Any]) -> str:
        """
        生成 Python 代码
        
        Args:
            analysis_result: 分析结果（来自 AnalyzerAgent）
            
        Returns:
            Python 代码字符串
        """
        # 使用工具生成基础模板
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]
        
        base_code = generate_code_template(file_analysis, pattern_info)
        
        # 使用 LLM 优化代码
        optimized_code = self._llm_optimize_code(base_code, analysis_result)
        
        return optimized_code
    
    def _llm_optimize_code(self, base_code: str, analysis_result: Dict[str, Any]) -> str:
        """使用 LLM 优化生成的代码"""
        system_prompt = """你是一个专业的 Python 开发专家。你的任务是优化和增强日志文件转 JSON 的转换代码。

生成的代码必须满足以下要求：
1. 包含完整的命令行参数解析（argparse）
2. 包含错误处理和异常捕获
3. 包含日志记录功能（logging 模块）
4. 正确处理检测到的特定日志格式
5. **最小化信息损失** - 这是最重要的要求
6. 生成结构合理的 JSON 输出
7. 包含详细的代码注释和文档字符串
8. 处理大文件时提供进度反馈（可选）

**关键要求 - 必须保留的语义和结构信息：**
- **节段信息**：必须识别并保留节段分隔符中的标题（如 `-------------------- Title --------------------`），在JSON中添加 `sections` 字段
- **表格标题和说明**：必须识别表格前的标题和说明文字，在表格对象中添加 `title` 和 `description` 字段
- **完整键名**：必须保留完整的键名（可能包含空格），不要简化键名（如 `BZ Etrk Hsrpgdbx Wxgbmucway Bjsosyhcanr` 不应简化为 `Bjsosyhcanr`）
- **表格列映射**：必须正确处理表格的所有列，包括第一列（空列），不要忽略任何列
- **结尾文本**：必须保留文件结尾的文本信息，在JSON中添加 `footer` 字段
- **文档结构**：必须保留原文件的逻辑结构和层次关系

请参考 desensitize.py 的代码风格，保持一致的编程风格。"""

        # 获取相似的成功模式作为参考
        similar_patterns = ""
        if self.memory:
            pattern_type = analysis_result["pattern_info"].get("pattern_type", "unknown")
            similar = self.memory.get_similar_patterns(pattern_type, limit=3)
            if similar:
                similar_patterns = "\n\n参考相似的成功模式：\n" + "\n".join([
                    f"- {p['file_format']}: {p['code_snippet'][:200]}..."
                    for p in similar
                ])

        user_prompt = f"""请优化以下 Python 代码，使其成为一个完整、生产就绪的日志文件转 JSON 转换脚本。

基础代码：
```python
{base_code}
```

分析结果摘要：
{analysis_result.get('summary', '')}

模式类型：{analysis_result['pattern_info'].get('pattern_type', 'unknown')}
{similar_patterns}

请确保代码：
- 完整且可以直接运行
- 包含所有必要的错误处理
- 有清晰的注释和文档
- 生成的 JSON 结构合理且易于 AI 读取
- **必须保留所有语义信息**（节段、表格标题、完整键名、结尾文本等）
- **必须正确处理表格的所有列**（包括空列）
- 参考 desensitize.py 的代码风格

特别注意：
- JSON 输出必须包含 `sections` 字段存储节段信息
- 表格对象必须包含 `title` 和 `description` 字段
- 键值对必须保留完整的键名（不简化）
- 必须正确处理表格的第一列（即使是空列）
- JSON 输出必须包含 `footer` 字段存储结尾文本

只返回优化后的 Python 代码，不需要其他说明。"""

        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
            
            response = self.llm.invoke(messages)
            code = response.content.strip()
            
            # 移除可能的 markdown 代码块标记
            if code.startswith("```python"):
                code = code[9:]
            if code.startswith("```"):
                code = code[3:]
            if code.endswith("```"):
                code = code[:-3]
            
            code = code.strip()
            
            # 保存成功的模式到记忆
            if self.memory:
                pattern_type = analysis_result["pattern_info"].get("pattern_type", "unknown")
                file_format = analysis_result["file_analysis"].get("file_path", "unknown")
                self.memory.add_successful_pattern(pattern_type, file_format, code[:500])
            
            return code
        except Exception as e:
            # 如果 LLM 优化失败，返回基础代码
            print(f"LLM 优化失败，使用基础代码: {e}")
            return base_code

