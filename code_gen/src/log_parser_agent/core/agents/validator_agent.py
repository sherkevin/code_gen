"""
验证 Agent：验证生成代码的语法和逻辑
"""
from typing import Dict, Any
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseChatModel

from ..tools import validate_generated_code


class ValidatorAgent:
    """验证 Agent"""
    
    def __init__(self, llm: BaseChatModel):
        """
        初始化验证 Agent
        
        Args:
            llm: 语言模型实例
        """
        self.llm = llm
    
    def validate(self, code: str) -> Dict[str, Any]:
        """
        验证代码
        
        Args:
            code: Python 代码字符串
            
        Returns:
            验证结果
        """
        # 使用工具进行基础验证
        validation_report = validate_generated_code(code)
        
        # 使用 LLM 进行逻辑审查
        llm_review = self._llm_review_code(code, validation_report)
        
        validation_report["llm_review"] = llm_review
        
        # 综合判断
        validation_report["overall_valid"] = (
            validation_report.get("syntax_valid", False) and
            validation_report.get("valid", False) and
            len(validation_report.get("errors", [])) == 0
        )
        
        return validation_report
    
    def _llm_review_code(self, code: str, validation_report: Dict[str, Any]) -> Dict[str, Any]:
        """使用 LLM 审查代码逻辑"""
        import time
        
        system_prompt = """你是一个代码审查专家。你的任务是审查 Python 代码的质量和逻辑。

请检查：
1. 代码逻辑是否正确
2. 错误处理是否完善
3. 代码是否能够正确处理各种边界情况
4. JSON 输出结构是否合理
5. 代码是否符合最佳实践

请提供具体的改进建议（如果有）。"""

        # 优化：如果代码太长，只发送关键部分
        code_lines = code.split('\n')
        if len(code_lines) > 400:
            # 代码太长，只发送前300行和后100行
            code_preview = '\n'.join(code_lines[:300]) + '\n... [中间部分省略] ...\n' + '\n'.join(code_lines[-100:])
            code_note = f"\n注意：代码较长（共{len(code_lines)}行），这里只显示前300行和后100行。"
        else:
            code_preview = code
            code_note = ""

        user_prompt = f"""请审查以下 Python 代码：

```python
{code_preview}
{code_note}
```

基础验证结果：
- 语法验证: {'通过' if validation_report.get('syntax_valid') else '失败'}
- 结构检查: {validation_report.get('structure_check', {})}
- 警告: {validation_report.get('warnings', [])}

请提供代码审查报告和改进建议（如果有）。"""

        try:
            # 诊断：计算 token 数量（如果可用）
            try:
                from ..utils.token_counter import count_tokens
                prompt_tokens = count_tokens(system_prompt + user_prompt)
                print(f"📊 [Token统计] 验证阶段发送约 {prompt_tokens:,} tokens")
            except Exception:
                pass
            
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
            
            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time
            print(f"⏱️  [性能] 验证阶段LLM调用耗时: {elapsed_time:.2f}秒")
            return {
                "review": response.content,
                "success": True,
            }
        except Exception as e:
            return {
                "error": str(e),
                "success": False,
            }

