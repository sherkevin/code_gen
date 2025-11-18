"""
Critic Agent：评估生成的代码质量并给出评分和反馈

Critic Agent 负责：
1. 评估代码质量（语法、结构、逻辑、可维护性等）
2. 给出0-100的评分
3. 生成详细的评判反馈（Markdown格式）
4. 判断是否达到质量阈值
5. 验证输出内容是否正确识别了格式
"""
import json
import re
from typing import Dict, Any, Optional, Tuple
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseChatModel

from ...tools.code_validator import (
    validate_python_syntax,
    validate_code_structure,
    execute_and_validate,
    check_code_quality
)
from ...tools.code_parser import parse_code_sections
from ...utils.logger import get_logger

logger = get_logger(__name__)


CRITIC_EVALUATION_SYSTEM_PROMPT = """你是一个专业的代码质量评估专家，负责评估Python转换器脚本的质量。

评估维度：
1. **代码正确性**（30分）：语法正确、逻辑正确、能够正确执行
2. **代码结构**（20分）：结构清晰、模块化、符合最佳实践
3. **错误处理**（15分）：完善的异常处理、边界情况处理
4. **代码可读性**（15分）：命名规范、注释充分、代码清晰
5. **功能完整性**（20分）：功能完整、符合需求、输出格式正确

评分标准：
- 90-100分：优秀，代码质量很高，可以直接使用
- 80-89分：良好，代码质量较好，有少量改进空间
- 70-79分：中等，代码质量一般，需要改进
- 60-69分：及格，代码质量较差，需要较大改进
- 0-59分：不及格，代码质量很差，需要大量改进

请根据代码的实际质量给出客观、准确的评分和详细的反馈意见。
"""

CRITIC_EVALUATION_USER_PROMPT_TEMPLATE = """请评估以下Python转换器脚本的质量。

**代码内容**:
```python
{code}
```

**测试文件路径**（如果可用）:
{test_file_path}

**执行验证结果**:
{validation_result}

请从以下维度进行评估：
1. 代码正确性：语法、逻辑、执行结果
2. 代码结构：模块化、组织方式
3. 错误处理：异常处理、边界情况
4. 代码可读性：命名、注释、清晰度
5. 功能完整性：功能实现、输出格式

**输出格式**（必须是有效的JSON）:
{{
    "score": 85,  // 0-100的整数评分
    "feedback": {{
        "overall": "整体评价内容",
        "table": "表格处理部分评价（如果有）",
        "kv": "键值对处理部分评价（如果有）",
        "description": "描述性文本处理部分评价（如果有）"
    }},
    "meets_threshold": true,  // 是否达到质量阈值（默认80分）
    "suggestions": ["建议1", "建议2"]  // 改进建议列表
}}

请只返回JSON格式，不要其他解释：
"""


class CriticAgent:
    """Critic Agent：评估代码质量并给出评分和反馈"""
    
    def __init__(self, llm: BaseChatModel, threshold: float = 80.0):
        """
        初始化Critic Agent
        
        Args:
            llm: 语言模型实例
            threshold: 质量阈值（默认80分），超过此分数认为代码质量合格
        """
        self.llm = llm
        self.threshold = threshold
    
    def evaluate(
        self,
        code: str,
        test_file_path: Optional[str] = None,
        previous_score: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        评估代码质量并给出评分和反馈
        
        Args:
            code: Python代码字符串
            test_file_path: 测试文件路径（用于执行验证）
            previous_score: 上一次的评分（用于对比改进）
        
        Returns:
            评估结果字典，包含：
            - score: 评分（0-100）
            - feedback: 反馈字典（Markdown格式的反馈内容）
            - meets_threshold: 是否达到质量阈值
            - suggestions: 改进建议列表
            - validation_result: 验证结果
            - improvement: 相比上一次的改进（如果有）
        """
        logger.info("🎯 [Critic Agent] 开始评估代码质量...")
        
        # 1. 执行确定性验证
        validation_result = execute_and_validate(code, test_file_path)
        
        # 2. 检查输出JSON内容（如果执行成功）
        content_validation = {}
        if validation_result.get("execution_success") and test_file_path:
            content_validation = self._validate_output_content(code, test_file_path, validation_result)
            # 将内容验证结果合并到验证结果中
            validation_result.update(content_validation)
        
        # 3. 使用LLM进行质量评估
        llm_evaluation = self._llm_evaluate(code, test_file_path, validation_result, previous_score)
        
        # 4. 结合验证结果和LLM评估
        final_score = self._calculate_final_score(llm_evaluation, validation_result)
        
        # 5. 生成反馈Markdown
        feedback_markdown = self._generate_feedback_markdown(llm_evaluation, validation_result)
        
        result = {
            "score": final_score,
            "feedback": llm_evaluation.get("feedback", {}),
            "feedback_markdown": feedback_markdown,
            "meets_threshold": final_score >= self.threshold,
            "suggestions": llm_evaluation.get("suggestions", []),
            "validation_result": validation_result,
            "improvement": None
        }
        
        # 6. 计算改进（如果有上一次评分）
        if previous_score is not None:
            improvement = final_score - previous_score
            result["improvement"] = improvement
            logger.info(f"📊 [Critic Agent] 评分: {final_score:.1f} (改进: {improvement:+.1f})")
        else:
            logger.info(f"📊 [Critic Agent] 评分: {final_score:.1f}")
        
        logger.info(f"{'✓' if result['meets_threshold'] else '✗'} [Critic Agent] 是否达到阈值 ({self.threshold}): {result['meets_threshold']}")
        
        return result
    
    def _llm_evaluate(
        self,
        code: str,
        test_file_path: Optional[str],
        validation_result: Dict[str, Any],
        previous_score: Optional[float]
    ) -> Dict[str, Any]:
        """使用LLM评估代码质量"""
        try:
            # 准备验证结果摘要
            validation_summary = {
                "syntax_valid": validation_result.get("syntax_valid", False),
                "execution_success": validation_result.get("execution_success", False),
                "json_valid": validation_result.get("json_valid", False),
                "errors": validation_result.get("errors", [])[:5],  # 只显示前5个错误
                "warnings": validation_result.get("warnings", [])[:5],
            }
            
            # 构建用户提示
            user_prompt = CRITIC_EVALUATION_USER_PROMPT_TEMPLATE.format(
                code=code[:5000],  # 限制代码长度，避免token过多
                test_file_path=test_file_path or "未提供",
                validation_result=json.dumps(validation_summary, ensure_ascii=False, indent=2)
            )
            
            messages = [
                SystemMessage(content=CRITIC_EVALUATION_SYSTEM_PROMPT),
                HumanMessage(content=user_prompt)
            ]
            
            response = self.llm.invoke(messages)
            
            # 提取响应内容，确保是字符串类型
            if hasattr(response, "content"):
                content = response.content
                if isinstance(content, str):
                    response_content = content
                elif isinstance(content, list):
                    # 如果是列表，转换为字符串
                    response_content = "\n".join(str(item) for item in content)
                else:
                    response_content = str(content)
            else:
                response_content = str(response)
            
            # 提取JSON响应
            evaluation = self._extract_json_response(response_content)
            
            return evaluation
            
        except Exception as e:
            logger.warning(f"⚠️ [Critic Agent] LLM评估失败: {e}，使用基础评估")
            return self._fallback_evaluation(validation_result)
    
    def _extract_json_response(self, response: str) -> Dict[str, Any]:
        """从LLM响应中提取JSON"""
        import re
        
        # 尝试提取JSON代码块
        json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response, re.DOTALL)
        if json_match:
            json_str = json_match.group(1)
        else:
            # 尝试直接查找JSON对象
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                json_str = json_match.group(0)
            else:
                json_str = response
        
        try:
            return json.loads(json_str)
        except json.JSONDecodeError:
            logger.warning(f"⚠️ [Critic Agent] JSON解析失败，使用默认评估")
            return self._default_evaluation()
    
    def _validate_output_content(
        self,
        code: str,
        test_file_path: str,
        validation_result: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        验证输出JSON内容是否正确识别了格式
        
        Args:
            code: 生成的代码
            test_file_path: 测试文件路径
            validation_result: 验证结果
        
        Returns:
            内容验证结果
        """
        import os
        import json
        from pathlib import Path
        
        result = {
            "content_valid": True,
            "format_detection_errors": [],
            "misclassified_blocks": []
        }
        
        # 检查是否有JSON输出文件
        # 通常输出文件会在output/json/目录下
        output_dir = Path(test_file_path).parent.parent.parent / "output" / "json"
        if not output_dir.exists():
            return result
        
        # 查找对应的JSON输出文件
        test_file_name = Path(test_file_path).stem
        json_files = list(output_dir.glob(f"{test_file_name}*.json"))
        
        if not json_files:
            return result
        
        # 读取最新的JSON文件
        json_file = sorted(json_files, key=lambda p: p.stat().st_mtime, reverse=True)[0]
        
        try:
            with open(json_file, "r", encoding="utf-8") as f:
                json_data = json.load(f)
            
            # 检查原始文件中是否有表格格式
            with open(test_file_path, "r", encoding="utf-8", errors="ignore") as f:
                original_lines = f.readlines()[:100]  # 检查前100行
            
            # 检测原始文件中的表格行
            table_row_pattern = re.compile(r'^\s*\|.*\|.*\|')
            original_table_lines = sum(1 for line in original_lines if table_row_pattern.match(line.strip()))
            
            # 检查JSON中是否正确识别了表格
            json_table_blocks = 0
            json_descriptive_blocks = 0
            
            sections = json_data.get("sections", [])
            for section in sections:
                blocks = section.get("blocks", [])
                for block in blocks:
                    block_type = block.get("blockType", "")
                    if block_type == "Table":
                        json_table_blocks += 1
                    elif block_type == "DescriptiveText":
                        # 检查描述性文本块是否实际上是表格
                        text = block.get("text", "")
                        if table_row_pattern.match(text.strip()):
                            json_descriptive_blocks += 1
                            result["misclassified_blocks"].append({
                                "type": "table_misclassified_as_text",
                                "text_preview": text[:100]
                            })
            
            # 如果原始文件有表格行，但JSON中没有正确识别，记录错误
            if original_table_lines > 10 and json_table_blocks == 0 and json_descriptive_blocks > 0:
                result["content_valid"] = False
                result["format_detection_errors"].append(
                    f"检测到{original_table_lines}行表格数据，但JSON中未正确识别为Table格式，"
                    f"而是被识别为DescriptiveText（{json_descriptive_blocks}个块）"
                )
                logger.warning(f"⚠️ [Critic Agent] 格式识别错误: {result['format_detection_errors'][0]}")
            
        except Exception as e:
            logger.warning(f"⚠️ [Critic Agent] 内容验证失败: {e}")
        
        return result
    
    def _calculate_final_score(
        self,
        llm_evaluation: Dict[str, Any],
        validation_result: Dict[str, Any]
    ) -> float:
        """计算最终评分（结合LLM评估和验证结果）"""
        llm_score = llm_evaluation.get("score", 50.0)
        
        # 验证结果影响评分
        penalty = 0.0
        
        # 语法错误：严重扣分
        if not validation_result.get("syntax_valid", False):
            penalty += 30.0
        
        # 执行失败：扣分
        if not validation_result.get("execution_success", False):
            penalty += 20.0
        
        # JSON格式错误：扣分
        if not validation_result.get("json_valid", False):
            penalty += 10.0
        
        # 内容验证错误：严重扣分（格式识别错误）
        if not validation_result.get("content_valid", True):
            penalty += 25.0
            format_errors = validation_result.get("format_detection_errors", [])
            if format_errors:
                logger.warning(f"⚠️ [Critic Agent] 格式识别错误，扣分: {format_errors[0]}")
        
        # 有错误：扣分
        errors = validation_result.get("errors", [])
        penalty += min(len(errors) * 5.0, 20.0)
        
        final_score = max(0.0, llm_score - penalty)
        
        return round(final_score, 1)
    
    def _generate_feedback_markdown(
        self,
        llm_evaluation: Dict[str, Any],
        validation_result: Dict[str, Any]
    ) -> str:
        """生成Markdown格式的反馈"""
        feedback = llm_evaluation.get("feedback", {})
        
        markdown_lines = ["# 评判反馈\n"]
        
        # 整体评价
        if feedback.get("overall"):
            markdown_lines.append("## 整体评价\n")
            markdown_lines.append(feedback["overall"])
            markdown_lines.append("")
        
        # 表格评价
        if feedback.get("table"):
            markdown_lines.append("## 表格评价\n")
            markdown_lines.append(feedback["table"])
            markdown_lines.append("")
        
        # KV评价
        if feedback.get("kv"):
            markdown_lines.append("## KV评价\n")
            markdown_lines.append(feedback["kv"])
            markdown_lines.append("")
        
        # 描述评价
        if feedback.get("description"):
            markdown_lines.append("## 描述评价\n")
            markdown_lines.append(feedback["description"])
            markdown_lines.append("")
        
        # 添加验证结果
        if not validation_result.get("syntax_valid", False):
            markdown_lines.append("## 验证问题\n")
            markdown_lines.append("- 代码存在语法错误，需要修复")
            markdown_lines.append("")
        
        if not validation_result.get("execution_success", False):
            markdown_lines.append("## 执行问题\n")
            markdown_lines.append("- 代码执行失败，需要检查逻辑")
            markdown_lines.append("")
        
        # 添加格式识别错误
        if not validation_result.get("content_valid", True):
            format_errors = validation_result.get("format_detection_errors", [])
            if format_errors:
                markdown_lines.append("## 格式识别问题\n")
                for error in format_errors:
                    markdown_lines.append(f"- {error}")
                markdown_lines.append("")
                markdown_lines.append("**严重问题**：代码未能正确识别表格格式，将表格数据错误识别为描述性文本。")
                markdown_lines.append("建议检查Router Agent的格式检测逻辑和代码生成逻辑。")
                markdown_lines.append("")
        
        # 添加改进建议
        suggestions = llm_evaluation.get("suggestions", [])
        if suggestions:
            markdown_lines.append("## 改进建议\n")
            for suggestion in suggestions:
                markdown_lines.append(f"- {suggestion}")
            markdown_lines.append("")
        
        return "\n".join(markdown_lines)
    
    def _fallback_evaluation(self, validation_result: Dict[str, Any]) -> Dict[str, Any]:
        """基础评估（当LLM评估失败时使用）"""
        score = 50.0  # 基础分
        
        if validation_result.get("syntax_valid", False):
            score += 20.0
        if validation_result.get("execution_success", False):
            score += 20.0
        if validation_result.get("json_valid", False):
            score += 10.0
        
        return {
            "score": score,
            "feedback": {
                "overall": "基础评估：代码质量需要进一步检查"
            },
            "suggestions": ["建议进行详细的代码审查"]
        }
    
    def _default_evaluation(self) -> Dict[str, Any]:
        """默认评估结果"""
        return {
            "score": 50.0,
            "feedback": {
                "overall": "无法完成详细评估，建议手动检查代码"
            },
            "suggestions": ["建议进行代码审查"]
        }

