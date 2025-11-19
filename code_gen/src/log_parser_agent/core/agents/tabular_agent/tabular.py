"""
表格格式专用 Agent：专门处理表格结构的日志文件
"""
import time
from pathlib import Path
from typing import Dict, Any, Optional, List
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseChatModel

from ...tools import generate_code_template
from ...tools.code_extractor import clean_code_response
from ...memory import ConversationMemory
from ...utils.logger import get_logger
from ...templates.agents.tabular.prompts import (
    TABULAR_AGENT_SYSTEM_PROMPT,
    TABULAR_AGENT_USER_PROMPT_TEMPLATE,
    TABULAR_AGENT_CORRECTION_PROMPT_TEMPLATE
)
from ...templates.agents.critic.prompts import (
    CRITIC_AGENT_SYSTEM_PROMPT,
    CRITIC_OPTIMIZATION_PROMPT_TEMPLATE
)
from .critic import TabularCritic  # type: ignore[import]

logger = get_logger(__name__)


def _load_input_guide() -> str:
    """加载表格智能体的输入格式指南"""
    try:
        # 从templates/agents/tabular/input.md加载
        current_file = Path(__file__).resolve()
        # 从 agents/tabular_agent/__init__.py 到 templates/agents/tabular/input.md
        # agents/tabular_agent/__init__.py -> agents/ -> core/ -> templates/agents/tabular/input.md
        guide_path = current_file.parent.parent.parent / "templates" / "agents" / "tabular" / "input.md"
        if guide_path.exists():
            return guide_path.read_text(encoding="utf-8")
        else:
            logger.warning(f"未找到输入格式指南: {guide_path}")
            return ""
    except Exception as e:
        logger.warning(f"加载输入格式指南失败: {e}")
        return ""


def _load_output_example() -> str:
    """加载表格智能体的输出格式示例"""
    try:
        # 从templates/agents/tabular/output.json加载
        current_file = Path(__file__).resolve()
        output_path = current_file.parent.parent.parent / "templates" / "agents" / "tabular" / "output.json"
        if output_path.exists():
            return output_path.read_text(encoding="utf-8")
        else:
            logger.warning(f"未找到输出格式示例: {output_path}")
            return ""
    except Exception as e:
        logger.warning(f"加载输出格式示例失败: {e}")
        return ""


class TabularAgent:
    """表格格式专用 Agent"""

    def __init__(self, llm: BaseChatModel, memory: Optional[ConversationMemory] = None):
        """
        初始化表格格式专用 Agent

        Args:
            llm: 语言模型实例
            memory: 记忆系统实例
        """
        self.llm = llm
        self.memory = memory
        # 初始化评判器
        self.critic = TabularCritic()

    def generate(
        self, 
        analysis_result: Dict[str, Any],
        validation_errors: Optional[list] = None,
        previous_code: Optional[str] = None,
        blocks: Optional[List[Dict[str, Any]]] = None,
        block_type: Optional[str] = None,
        file_path: Optional[str] = None,
    ) -> str:
        """
        生成专门处理表格格式的 Python 代码

        Args:
            analysis_result: 分析结果（来自 AnalyzerAgent）
            validation_errors: 验证错误列表（用于修正模式）
            previous_code: 上一次生成的代码（用于修正模式）
            blocks: 块列表（新架构：基于块生成）
            block_type: 块类型（新架构）

        Returns:
            Python 代码字符串
        """
        # 判断是否为修正模式
        is_correction_mode = validation_errors and previous_code
        
        # 判断是否为块模式（新架构）
        is_block_mode = blocks is not None and len(blocks) > 0
        
        if is_correction_mode:
            logger.info("📊 [表格 Agent] 开始修正代码...")
        elif is_block_mode and blocks:
            logger.info(f"📊 [表格 Agent] 开始为 {len(blocks)} 个 Table 块生成脚本...")
        else:
            logger.info("📊 [表格 Agent] 开始生成表格格式专用代码...")

        # 如果使用块模式且有原始文件路径，生成基于真实样本的脚本
        if is_block_mode and blocks:
            if file_path:
                return self._generate_block_based_code(blocks, block_type or "Table", file_path)
            logger.warning("⚠️ [表格 Agent] 缺少 file_path，无法加载样本，回退到模板模式")

        # 使用工具生成基础模板
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        base_code = generate_code_template(file_analysis, pattern_info)

        # 使用专门的表格优化逻辑
        if is_correction_mode:
            # 类型断言：is_correction_mode 确保这两个参数不为 None
            assert validation_errors is not None and previous_code is not None
            optimized_code = self._llm_correct_tabular_code(
                base_code, 
                analysis_result,
                validation_errors,
                previous_code
            )
        else:
            optimized_code = self._llm_optimize_tabular_code(base_code, analysis_result)

        logger.info("✓ [表格 Agent] 表格专用代码生成完成")
        return optimized_code
    
    def _generate_block_based_code(self, blocks: List[Dict[str, Any]], block_type: str, file_path: str) -> str:
        """
        基于块生成代码（新架构，带评判器循环，使用真实样本）
        
        Args:
            blocks: 块列表（用于提取样本）
            block_type: 块类型
            file_path: 原始文件路径（用于提取样本）
            
        Returns:
            Python 代码字符串
        """
        return self._generate_dynamic_block_code(blocks, file_path, block_type)
    

    def _read_block_samples(
        self,
        file_path: str,
        blocks: List[Dict[str, Any]],
        max_samples: int = 3,
    ) -> List[str]:
        """从原始文件或块内容中提取样本文本"""
        samples: List[str] = []
        lines: List[str] = []

        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
                lines = file.readlines()
        except Exception as err:
            logger.warning(f"⚠️ [表格 Agent] 读取文件样本失败: {err}")

        for block in blocks[:max_samples]:
            content = block.get("content")
            if isinstance(content, str) and content.strip():
                samples.append(content.strip("\n"))
                continue

            start_line = block.get("start_line")
            end_line = block.get("end_line")
            if isinstance(start_line, int) and isinstance(end_line, int) and lines:
                start_idx = max(start_line - 1, 0)
                end_idx = min(end_line, len(lines))
                snippet = "".join(lines[start_idx:end_idx])
                if snippet.strip():
                    samples.append(snippet.strip("\n"))

        return samples

    def _generate_dynamic_block_code(
        self,
        blocks: List[Dict[str, Any]],
        file_path: str,
        block_type: str,
    ) -> str:
        """基于真实样本动态生成代码，带 Critic 迭代"""
        samples = self._read_block_samples(file_path, blocks)
        if not samples:
            logger.warning("⚠️ [表格 Agent] 未能提取任何样本，将使用占位文本")
            samples = ["(无法读取表格样本)"]

        max_iterations = 3
        threshold_score = 80
        best_code: Optional[str] = None
        best_score = 0
        current_code: str = ""
        critic_feedback: str = ""

        for iteration in range(max_iterations):
            logger.info(f"🔄 [表格 Agent] 动态生成迭代 {iteration + 1}/{max_iterations}")

            if iteration == 0:
                current_code = self._llm_generate_initial_code(samples, block_type)
            else:
                current_code = self._llm_fix_code(current_code, critic_feedback, samples)

            evaluation = self.critic.evaluate({"code": current_code}, blocks=blocks, block_type=block_type)
            score = evaluation.get("score", 0)
            suggestions = evaluation.get("suggestions") or evaluation.get("details")
            critic_feedback = self._format_critic_feedback(suggestions)

            logger.info(f"📊 [表格 Agent] 评判器评分: {score}/100")
            if critic_feedback:
                logger.info(f"💡 [表格 Agent] 改进建议: {critic_feedback}")

            if score > best_score:
                best_score = score
                best_code = current_code

            if score >= threshold_score:
                logger.info(f"✓ [表格 Agent] 评分达到阈值 ({threshold_score})，停止迭代")
                break

        return best_code or current_code

    def _format_critic_feedback(self, suggestions: Any) -> str:
        """将 Critic 建议格式化为字符串"""
        if not suggestions:
            return ""
        if isinstance(suggestions, list):
            return "; ".join(str(item) for item in suggestions if item)
        return str(suggestions)

    def _build_sample_section(self, samples: List[str]) -> str:
        """构建样本文本片段"""
        formatted = []
        for idx, sample in enumerate(samples, start=1):
            formatted.append(f"--- SAMPLE {idx} ---\n{sample}\n---------------------")
        return "\n\n".join(formatted)

    def _llm_generate_initial_code(self, samples: List[str], block_type: str) -> str:
        """让 LLM 根据真实样本生成初版代码（强制使用列宽切分逻辑）"""
        input_guide = _load_input_guide()
        output_example = _load_output_example()
        sample_text = self._build_sample_section(samples)

        # 核心修改：System Prompt 强制定义解析策略
        system_prompt = (
            "你是一个资深的 Python 数据解析工程师，专门处理复杂的 ASCII 网格表（Grid Tables）。\n"
            "你的任务是编写一个健壮的解析函数。由于表格单元格可能包含换行、特殊字符（如 []），且行首可能没有竖线，"
            "**严禁使用简单的 `split('|')` 来分割数据行**。必须采用 **基于分隔线的列宽切分（Fixed-Width Slicing）** 策略。\n\n"
            "**核心算法要求**：\n"
            "1. **定位分隔线**：在表格内容中找到定义列宽的结构行（通常由 `+`, `-`, `=` 构成，如 `+---+---+`）。\n"
            "2. **计算列索引**：解析该行，记录每一列在字符串中的 `start_index` 和 `end_index`。\n"
            "3. **切分数据行**：对于每一行数据文本，不要 split，而是根据计算出的索引范围直接切片（slice）提取内容。\n"
            "4. **逻辑行合并**：如果一个单元格的内容被换行符截断（跨越多行），必须将其合并。通常两个水平分隔线（`+---+`）之间的所有文本行属于同一个逻辑行（Logical Row）。"
        )

        user_prompt = (
            "请编写一个 Python 函数 `process_table_block(content: str) -> Dict[str, Any] | None`。\n"
            "content 是表格块的原始字符串。\n\n"
            "### 待处理的真实样本（请仔细观察换行和列对齐）\n"
            f"{sample_text}\n\n"
            "### 代码编写规范\n"
            "1. **自包含性**：如果需要辅助函数（如解析分隔线的函数），请将其定义在 `process_table_block` 函数内部，防止全局命名冲突。\n"
            "2. **表头识别**：观察样本，通常双线 `+===+` 上方是表头。多行表头需合并（用 `/` 连接）。\n"
            "3. **容错处理**：如果某行数据为空或不仅包含空格，应跳过；如果数据行切片后为空，需填补默认值。\n"
            "4. **语法检查**：请仔细检查正则表达式字符串的引号是否闭合（例如避免 `r'^pattern'` 这种单引号未闭合错误）。\n"
            "5. **返回格式**：必须严格符合以下结构：\n"
            "   - `blockType`: \"Table\"\n"
            "   - `headers`: [STRING, ...]\n"
            "   - `rows`: [{COL_NAME: VALUE, ...}, ...]\n"
            "6. 仅输出 Python 代码，包含必要的 import（如 `re`）。\n"
        )

        if output_example:
            system_prompt += f"\n\n最终输出 JSON 需符合：\n{output_example}"

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ]
        
        start_time = time.time()
        response = self.llm.invoke(messages)
        logger.debug(f"⏱️  [表格 Agent] 初次生成耗时: {time.time() - start_time:.2f}秒")
        return clean_code_response(str(response.content))

    def _llm_fix_code(self, previous_code: str, feedback: str, samples: List[str]) -> str:
        """根据 Critic 反馈修正代码"""
        sample_text = self._build_sample_section(samples)
        feedback_text = feedback or "解析结果严重缺失或存在语法错误，请检查是否因为使用了 split 而非列宽切片。"

        user_prompt = (
            "之前的代码在解析复杂网格表时失败了（通常是因为 `split` 无法处理单元格换行，或者生成的正则存在语法错误）。\n"
            "请重写代码，严格遵循 **'解析分隔线确定列宽 -> 按索引切片提取数据 -> 合并跨行内容'** 的流程。\n\n"
            "### 真实样本\n"
            f"{sample_text}\n\n"
            "### 之前的代码\n"
            f"```python\n{previous_code}\n```\n\n"
            "### 必须修复的问题\n"
            f"{feedback_text}\n\n"
            "### 修正要求\n"
            "1. **检查语法错误**：确保所有正则表达式字符串正确闭合（例如 `r\"pattern\"`）。\n"
            "2. **列宽切分**：必须通过正则找到 `+---+` 或 `+===+` 这样的行来计算列的物理边界（span）。\n"
            "3. **数据提取**：读取数据行时，利用这些边界进行 `line[start:end]` 切片。\n"
            "4. **多行合并**：如果两个分隔线之间有多行文本，它们属于同一行数据（Multi-line Cell），请务必将它们合并。\n"
            "请输出完整的、修正后的 Python 代码。"
        )

        messages = [
            SystemMessage(content="你是一个擅长修复复杂文本解析问题的 Python 专家。"),
            HumanMessage(content=user_prompt),
        ]
        
        start_time = time.time()
        response = self.llm.invoke(messages)
        logger.debug(f"⏱️  [表格 Agent] 代码修正耗时: {time.time() - start_time:.2f}秒")
        return clean_code_response(str(response.content))

    def _llm_optimize_tabular_code(self, base_code: str, analysis_result: Dict[str, Any]) -> str:
        """使用 LLM 优化表格格式代码"""
        # 加载输入格式指南和输出格式示例
        input_guide = _load_input_guide()
        output_example = _load_output_example()
        
        output_section = ""
        if output_example:
            output_section = f"""

## 期望的输出格式示例

生成的代码应该输出符合以下JSON格式的数据：

```json
{output_example}
```

**重要要求**：
- 必须严格按照上述格式输出JSON
- `blockType` 必须是 "Table"
- `headers` 必须是字符串数组，不能为空，不能是纯数字
- `rows` 必须是对象数组，每个对象的键必须对应 `headers` 中的列名
- 嵌套表头使用 `/` 分隔（如 "父表头/子表头"）
- 如果表头为空，应返回 `None`（跳过此块）
- 数据行限制为前10行
"""
        
        system_prompt = f"""{TABULAR_AGENT_SYSTEM_PROMPT}

## 输入格式规范

{input_guide}
{output_section}
"""

        # 提取表格相关信息
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        # 构建表格分析摘要
        tabular_summary = {
            "has_headers": self._detect_headers(pattern_info),
            "column_count": self._estimate_columns(pattern_info),
            "data_types": self._infer_data_types(pattern_info),
            "sample_structure": self._extract_table_structure(pattern_info)
        }

        user_prompt = TABULAR_AGENT_USER_PROMPT_TEMPLATE.format(
            total_lines=file_analysis.get('total_lines', 0),
            delimiters=file_analysis.get('delimiters', []),
            tabular_summary=tabular_summary,
            base_code=base_code
        )

        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]

            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time
            logger.debug(f"⏱️  [表格 Agent] LLM代码优化耗时: {elapsed_time:.2f}秒")

            # 尝试计算token数量
            try:
                from ...utils.token_counter import count_tokens
                prompt_tokens = count_tokens(system_prompt + user_prompt)
                response_tokens = count_tokens(str(response.content))
                logger.debug(f"📊 [表格 Agent] Token统计 - 输入: {prompt_tokens:,}, 输出: {response_tokens:,}")
            except Exception:
                pass

            # 提取纯代码
            cleaned_code = clean_code_response(str(response.content))
            return cleaned_code

        except Exception as e:
            logger.warning(f"⚠️ [表格 Agent] LLM优化失败: {e}，返回原始代码", exc_info=True)
            return base_code

    def _detect_headers(self, pattern_info: Dict[str, Any]) -> bool:
        """检测是否存在表头"""
        sections = pattern_info.get("sections", [])
        for section in sections:
            # section 是一个字典，包含 title, separator, content 等字段
            title = section.get("title", "")
            if title and ("header" in title.lower() or "表头" in title.lower()):
                return True
        return False

    def _estimate_columns(self, pattern_info: Dict[str, Any]) -> int:
        """估算列数"""
        tabular_info = pattern_info.get("tabular_info", {})
        if tabular_info and "columns" in tabular_info:
            return len(tabular_info["columns"])

        # 从示例行估算
        sample_lines = pattern_info.get("sample_lines", [])
        max_pipes = 0
        for line in sample_lines[:10]:
            pipe_count = line.count('|')
            max_pipes = max(max_pipes, pipe_count)

        return max_pipes - 1 if max_pipes > 1 else 4  # 默认4列

    def _infer_data_types(self, pattern_info: Dict[str, Any]) -> Dict[str, str]:
        """推断数据类型"""
        return {
            "timestamp": "detected",  # 通常表格都有时间戳
            "numeric": "detected",    # 大部分表格包含数值
            "text": "detected"        # 也包含文本
        }

    def _extract_table_structure(self, pattern_info: Dict[str, Any]) -> str:
        """提取表格结构示例"""
        sample_lines = pattern_info.get("sample_lines", [])[:5]
        return "\n".join(sample_lines)
    
    def _llm_correct_tabular_code(
        self, 
        base_code: str, 
        analysis_result: Dict[str, Any],
        validation_errors: list,
        previous_code: str
    ) -> str:
        """使用 LLM 修正表格格式代码"""
        system_prompt = TABULAR_AGENT_SYSTEM_PROMPT
        
        # 格式化错误信息
        errors_text = "\n".join([f"- {error}" for error in validation_errors[:10]])  # 限制错误数量
        
        user_prompt = TABULAR_AGENT_CORRECTION_PROMPT_TEMPLATE.format(
            previous_code=previous_code[:2000],  # 限制代码长度
            validation_errors=errors_text
        )
        
        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
            
            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time
            logger.debug(f"⏱️  [表格 Agent] LLM代码修正耗时: {elapsed_time:.2f}秒")
            
            # 提取纯代码
            cleaned_code = clean_code_response(str(response.content))
            return cleaned_code
            
        except Exception as e:
            logger.warning(f"⚠️ [表格 Agent] LLM修正失败: {e}，返回原始代码", exc_info=True)
            return base_code
    
    def optimize_section(self, section_code: str, feedback: str, full_code_context: str) -> str:
        """
        根据反馈优化代码块（分块优化模式）
        
        Args:
            section_code: 需要优化的代码块
            feedback: 评判反馈内容
            full_code_context: 完整代码上下文
            
        Returns:
            优化后的代码块
        """
        logger.info("📊 [表格 Agent] 开始分块优化表格代码...")
        
        system_prompt = CRITIC_AGENT_SYSTEM_PROMPT
        
        user_prompt = CRITIC_OPTIMIZATION_PROMPT_TEMPLATE.format(
            section_type="表格处理部分 (TABLE)",
            full_code_context=full_code_context[:3000],  # 限制上下文长度
            section_code=section_code,
            feedback=feedback
        )
        
        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
            
            start_time = time.time()
            response = self.llm.invoke(messages)
            elapsed_time = time.time() - start_time
            logger.debug(f"⏱️  [表格 Agent] 分块优化耗时: {elapsed_time:.2f}秒")
            
            # 清理响应内容，移除可能的代码块标记
            optimized_code = str(response.content).strip()
            # 移除可能的markdown代码块标记
            if optimized_code.startswith("```python"):
                optimized_code = optimized_code[9:]
            if optimized_code.startswith("```"):
                optimized_code = optimized_code[3:]
            if optimized_code.endswith("```"):
                optimized_code = optimized_code[:-3]
            optimized_code = optimized_code.strip()
            
            return optimized_code
            
        except Exception as e:
            logger.warning(f"⚠️ [表格 Agent] 分块优化失败: {e}，返回原始代码块", exc_info=True)
            return section_code
