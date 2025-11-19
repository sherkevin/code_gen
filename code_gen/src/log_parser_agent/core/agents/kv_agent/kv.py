"""
键值对格式专用 Agent：专门处理键值对结构的日志文件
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
from ...templates.agents.kv.prompts import (
    KV_AGENT_SYSTEM_PROMPT,
    KV_AGENT_USER_PROMPT_TEMPLATE,
    KV_AGENT_CORRECTION_PROMPT_TEMPLATE
)
from ...templates.agents.critic.prompts import (
    CRITIC_AGENT_SYSTEM_PROMPT,
    CRITIC_OPTIMIZATION_PROMPT_TEMPLATE
)
from .critic import KVCritic

logger = get_logger(__name__)


def _load_input_guide() -> str:
    """加载键值对智能体的输入格式指南"""
    try:
        # 从templates/agents/kv/input.md加载
        current_file = Path(__file__).resolve()
        # 从 agents/kv_agent/__init__.py 到 templates/agents/kv/input.md
        # agents/kv_agent/__init__.py -> agents/ -> core/ -> templates/agents/kv/input.md
        guide_path = current_file.parent.parent.parent / "templates" / "agents" / "kv" / "input.md"
        if guide_path.exists():
            return guide_path.read_text(encoding="utf-8")
        else:
            logger.warning(f"未找到输入格式指南: {guide_path}")
            return ""
    except Exception as e:
        logger.warning(f"加载输入格式指南失败: {e}")
        return ""


def _load_output_example() -> str:
    """加载键值对智能体的输出格式示例"""
    try:
        # 从templates/agents/kv/output.json加载
        current_file = Path(__file__).resolve()
        output_path = current_file.parent.parent.parent / "templates" / "agents" / "kv" / "output.json"
        if output_path.exists():
            return output_path.read_text(encoding="utf-8")
        else:
            logger.warning(f"未找到输出格式示例: {output_path}")
            return ""
    except Exception as e:
        logger.warning(f"加载输出格式示例失败: {e}")
        return ""


class KVAgent:
    """键值对格式专用 Agent"""

    def __init__(self, llm: BaseChatModel, memory: Optional[ConversationMemory] = None):
        """
        初始化键值对格式专用 Agent

        Args:
            llm: 语言模型实例
            memory: 记忆系统实例
        """
        self.llm = llm
        self.memory = memory
        # 初始化评判器
        self.critic = KVCritic()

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
        生成专门处理键值对格式的 Python 代码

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
            logger.info("🔑 [KV Agent] 开始修正代码...")
        elif is_block_mode:
            logger.info(f"🔑 [KV Agent] 开始为 {len(blocks)} 个 KeyValues 块生成脚本...")
        else:
            logger.info("🔑 [KV Agent] 开始生成键值对格式专用代码...")

        # 如果使用块模式，生成基于块的脚本
        if is_block_mode:
            return self._generate_block_based_code(blocks, block_type or "KeyValues")
        
        # 使用工具生成基础模板
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        base_code = generate_code_template(file_analysis, pattern_info)

        # 使用专门的键值对优化逻辑
        if is_correction_mode:
            # 类型断言：is_correction_mode 确保这两个参数不为 None
            assert validation_errors is not None and previous_code is not None
            optimized_code = self._llm_correct_kv_code(
                base_code, 
                analysis_result,
                validation_errors,
                previous_code
            )
        else:
            optimized_code = self._llm_optimize_kv_code(base_code, analysis_result)

        logger.info("✓ [KV Agent] 键值对专用代码生成完成")
        return optimized_code
    
    def _generate_block_based_code(self, blocks: List[Dict[str, Any]], block_type: str) -> str:
        """
        基于块生成代码（新架构，带评判器循环）
        
        Args:
            blocks: 块列表（用于参考，但只生成一个通用函数）
            block_type: 块类型
            
        Returns:
            Python 代码字符串
        """
        max_iterations = 3
        threshold_score = 80
        best_code = None
        best_score = 0
        
        for iteration in range(max_iterations):
            logger.info(f"🔄 [KV Agent] 代码生成迭代 {iteration + 1}/{max_iterations}")
            
            # 生成代码
            generated_code = self._generate_single_iteration_code(blocks, block_type)
            
            # 调用评判器评估（将代码作为result字典传递）
            evaluation = self.critic.evaluate({"code": generated_code}, blocks=blocks, block_type=block_type)
            score = evaluation.get("score", 0)
            suggestions = evaluation.get("suggestions", [])
            
            logger.info(f"📊 [KV Agent] 评判器评分: {score}/100")
            if suggestions:
                logger.info(f"💡 [KV Agent] 改进建议: {suggestions}")
            
            # 记录最佳代码
            if score > best_score:
                best_score = score
                best_code = generated_code
            
            # 如果评分达到阈值，停止迭代
            if score >= threshold_score:
                logger.info(f"✓ [KV Agent] 评分达到阈值 ({threshold_score})，停止迭代")
                return best_code or generated_code
            
            # 如果还有迭代次数，根据建议调整代码（目前占位实现）
            if iteration < max_iterations - 1:
                logger.info(f"⚠️ [KV Agent] 评分未达阈值，将根据建议调整后重新生成")
                # TODO: 根据suggestions调整代码生成逻辑
        
        # 达到最大迭代次数，返回最佳代码
        logger.info(f"⚠️ [KV Agent] 达到最大迭代次数 ({max_iterations})，返回最佳代码 (评分: {best_score})")
        return best_code if best_code else (generated_code if 'generated_code' in locals() else "")
    
    def _generate_single_iteration_code(self, blocks: List[Dict[str, Any]], block_type: str) -> str:
        """
        生成单次迭代的代码（内部方法）
        
        Args:
            blocks: 块列表
            block_type: 块类型
            
        Returns:
            Python 代码字符串
        """
        # 生成一个通用的处理函数（每个类型一个函数，多次调用）
        func_name = f"process_{block_type.lower()}_block"
        func_code = f'''def {func_name}(content: str) -> Dict[str, Any]:
    """
    处理 KeyValues 块（通用函数，可处理任意KeyValues块）
    
    Args:
        content: 块的原始文本内容（来自blocks.json）
        
    Returns:
        符合 KeyValues output.json 格式的字典
    """
    import re
    
    result = {{
        "blockType": "KeyValues",
        "title": None,
        "data": {{}},
    }}
    
    # 将content按行分割（保留原始行结构）
    block_lines = content.split("\\n") if content else []
    
    # 解析键值对
    kv_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_\\s]+?)\\s*[:=]\\s*")
    
    for line in block_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("+", "-", "=", "#")):
            continue
        
        # 匹配键值对
        matches = list(kv_pattern.finditer(stripped))
        if matches:
            for i, match in enumerate(matches):
                key = match.group(1).strip()
                value_start = match.end()
                value_end = matches[i + 1].start() if i + 1 < len(matches) else len(stripped)
                value = stripped[value_start:value_end].strip().strip("|").strip()
                
                if key and value:
                    result["data"][key] = value
    
    return result
'''
        # 生成完整脚本（只有一个通用函数）
        code = f'''"""
KeyValues 块处理脚本
自动生成：通用KeyValues块处理函数（可处理任意KeyValues块）
"""
from typing import Dict, Any, List

{func_code}
'''
        return code

    def _llm_optimize_kv_code(self, base_code: str, analysis_result: Dict[str, Any]) -> str:
        """使用 LLM 优化键值对格式代码"""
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
- `blockType` 必须是 "KeyValues"
- `data` 必须是对象，键为键名，值为对应的值
- 值可以是字符串、数字、null或包含换行符的字符串
- 保留完整的键名，不要简化或修改
"""
        
        system_prompt = f"""{KV_AGENT_SYSTEM_PROMPT}

## 输入格式规范

{input_guide}
{output_section}
"""

        # 提取键值对相关信息
        file_analysis = analysis_result["file_analysis"]
        pattern_info = analysis_result["pattern_info"]

        # 构建键值对分析摘要
        kv_summary = {
            "key_value_pairs": pattern_info.get("key_value_pairs", [])[:10],  # 只显示前10个
            "has_hierarchy": self._detect_hierarchy(pattern_info),
            "separators": self._detect_separators(pattern_info),
            "value_types": self._infer_value_types(pattern_info),
            "sample_structure": self._extract_kv_structure(pattern_info)
        }

        user_prompt = KV_AGENT_USER_PROMPT_TEMPLATE.format(
            total_lines=file_analysis.get('total_lines', 0),
            delimiters=file_analysis.get('delimiters', []),
            kv_summary=kv_summary,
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
            logger.debug(f"⏱️  [KV Agent] LLM代码优化耗时: {elapsed_time:.2f}秒")

            # 尝试计算token数量
            try:
                from ...utils.token_counter import count_tokens
                prompt_tokens = count_tokens(system_prompt + user_prompt)
                response_tokens = count_tokens(response.content)
                logger.debug(f"📊 [KV Agent] Token统计 - 输入: {prompt_tokens:,}, 输出: {response_tokens:,}")
            except Exception:
                pass

            # 提取纯代码
            cleaned_code = clean_code_response(response.content)
            return cleaned_code

        except Exception as e:
            logger.warning(f"⚠️ [KV Agent] LLM优化失败: {e}，返回原始代码", exc_info=True)
            return base_code

    def _detect_hierarchy(self, pattern_info: Dict[str, Any]) -> bool:
        """检测是否存在层次结构"""
        sample_lines = pattern_info.get("sample_lines", [])
        indented_lines = [line for line in sample_lines if line.startswith(' ') or line.startswith('\t')]
        return len(indented_lines) > len(sample_lines) * 0.1  # 10%以上行有缩进

    def _detect_separators(self, pattern_info: Dict[str, Any]) -> list:
        """检测使用的分隔符"""
        separators = []
        sample_lines = pattern_info.get("sample_lines", [])[:20]

        if any(': ' in line for line in sample_lines):
            separators.append(': ')
        if any(' = ' in line for line in sample_lines):
            separators.append(' = ')
        if any(':' in line and ': ' not in line for line in sample_lines):
            separators.append(':')

        return separators

    def _infer_value_types(self, pattern_info: Dict[str, Any]) -> Dict[str, bool]:
        """推断值类型"""
        kv_pairs = pattern_info.get("key_value_pairs", [])
        types = {"string": False, "number": False, "boolean": False, "list": False}

        for pair in kv_pairs:
            value = pair.get("value", "").strip()
            if value.replace('.', '').replace('-', '').isdigit():
                types["number"] = True
            elif value.lower() in ['true', 'false', 'yes', 'no']:
                types["boolean"] = True
            elif value.startswith('[') and value.endswith(']'):
                types["list"] = True
            elif len(value) > 0:
                types["string"] = True

        return types

    def _extract_kv_structure(self, pattern_info: Dict[str, Any]) -> str:
        """提取键值对结构示例"""
        kv_pairs = pattern_info.get("key_value_pairs", [])[:5]
        sample_lines = pattern_info.get("sample_lines", [])[:5]
        return "\n".join(sample_lines)
    
    def _llm_correct_kv_code(
        self, 
        base_code: str, 
        analysis_result: Dict[str, Any],
        validation_errors: list,
        previous_code: str
    ) -> str:
        """使用 LLM 修正键值对格式代码"""
        system_prompt = KV_AGENT_SYSTEM_PROMPT
        
        # 格式化错误信息
        errors_text = "\n".join([f"- {error}" for error in validation_errors[:10]])
        
        user_prompt = KV_AGENT_CORRECTION_PROMPT_TEMPLATE.format(
            previous_code=previous_code[:2000],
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
            logger.debug(f"⏱️  [KV Agent] LLM代码修正耗时: {elapsed_time:.2f}秒")
            
            # 提取纯代码
            cleaned_code = clean_code_response(response.content)
            return cleaned_code
            
        except Exception as e:
            logger.warning(f"⚠️ [KV Agent] LLM修正失败: {e}，返回原始代码", exc_info=True)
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
        logger.info("🔑 [KV Agent] 开始分块优化键值对代码...")
        
        system_prompt = CRITIC_AGENT_SYSTEM_PROMPT
        
        user_prompt = CRITIC_OPTIMIZATION_PROMPT_TEMPLATE.format(
            section_type="键值对处理部分 (KV)",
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
            logger.debug(f"⏱️  [KV Agent] 分块优化耗时: {elapsed_time:.2f}秒")
            
            # 清理响应内容，移除可能的代码块标记
            optimized_code = response.content.strip()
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
            logger.warning(f"⚠️ [KV Agent] 分块优化失败: {e}，返回原始代码块", exc_info=True)
            return section_code
