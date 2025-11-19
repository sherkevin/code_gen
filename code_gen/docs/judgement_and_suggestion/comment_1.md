### 🚫 问题根源分析

目前的 `TabularAgent` (在 `tabular.py` 中) 存在一个严重的逻辑设计缺陷：

1.  **使用的是“静态模板”而非“动态生成”**：
    尽管整个项目旨在利用 LLM 的能力，但 `TabularAgent` 在处理 Block 模式时，实际上调用的是 `_generate_single_iteration_code` 方法。**这个方法内部返回的是一段完全硬编码的、静态的 Python 字符串**（包含固定的正则表达式和启发式逻辑）。
    这意味着：**无论你输入什么样的 `.rpt` 文件，它生成的代码永远是一样的**。它根本没有利用 LLM 去“看”你的文件内容，也没有根据文件特殊的表头结构（如 `+===+` 分隔符或多行表头）来定制代码。

2.  **“假”的迭代优化**：
    `_generate_block_based_code` 中虽然有一个 `max_iterations` 的循环，旨在通过 Critic 的反馈来优化代码。但由于核心生成函数 `_generate_single_iteration_code` 是静态的，它不接受“修改建议”作为输入。因此，**无论循环多少次，生成的代码都是未修改的初始版本**。

3.  **上下文缺失**：
    在生成阶段，Agent 甚至没有读取源文件内容，仅仅根据块的元数据（行号）在盲目工作。没有看到具体的 ASCII 表格样子，LLM 就无法写出正确的解析逻辑。

-----

### ✅ 解决方案

我们需要对代码进行两个关键的修改，让 Agent 真正“活”过来：

1.  **修改 `workflow.py`**：将源文件路径 `file_path` 传递给生成节点，以便 Agent 可以读取文件样本。
2.  **重构 `tabular.py`**：
      * **读取样本**：根据 Block 的行号，从文件中提取真实的表格文本片段。
      * **LLM 动态生成**：构建 Prompt，将这些真实的表格片段展示给 LLM，要求 LLM 编写针对这种特定格式的解析函数（而不是使用通用模板）。
      * **真正的迭代**：在重试循环中，将 Critic 的反馈和上一次的代码通过 Prompt 传回给 LLM，让它进行修正。

以下是修复后的代码。

### 1\. 修改 `code_gen/src/log_parser_agent/workflow.py`

我们需要在 `generate_node` 中将 `file_path` 传递给 `agent.generate`。

```python
# 请替换 code_gen/src/log_parser_agent/workflow.py 中的 generate_node 函数

def generate_node(tabular_agent: TabularAgent, kv_agent: KVAgent, description_agent: DescriptionAgent):
    """代码生成节点 - 为每个blockType生成对应的脚本"""
    def node(state: AgentState) -> AgentState:
        import json
        import time
        from datetime import datetime
        from pathlib import Path
        
        grouped_blocks = state.get("grouped_blocks", {})
        analysis_result = state.get("analysis_result", {})
        file_path = state.get("file_path", "")  # 获取文件路径
        tmp_dir = Path(state.get("tmp_dir", ""))
        log_dir = Path(state.get("log_dir", ""))
        
        # ... (中间的日志保存代码保持不变) ...
        
            try:
                # ... (Input日志保存代码保持不变) ...
                
                # 🚀 关键修改：将 file_path 传递给 generate 方法
                generated_code = agent.generate(
                    analysis_result,
                    blocks=blocks,
                    block_type=block_type,
                    file_path=file_path  # 新增参数
                )
                
                # ... (后续保存代码保持不变) ...
                
            except Exception as e:
                logger.error(f"✗ [{agent_name}] 生成脚本失败: {e}", exc_info=True)
                raise
        
        # ... (后续代码保持不变) ...
        
        return state
    
    return node
```

### 2\. 重写 `code_gen/src/log_parser_agent/core/agents/tabular_agent/tabular.py`

这是核心修改。我们将移除硬编码的逻辑，改为提取样本并让 LLM 编写代码。

````python
"""
表格格式专用 Agent：专门处理表格结构的日志文件 (完全重构版)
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
from .critic import TabularCritic

logger = get_logger(__name__)

class TabularAgent:
    """表格格式专用 Agent"""

    def __init__(self, llm: BaseChatModel, memory: Optional[ConversationMemory] = None):
        self.llm = llm
        self.memory = memory
        self.critic = TabularCritic()

    def generate(
        self, 
        analysis_result: Dict[str, Any],
        validation_errors: Optional[list] = None,
        previous_code: Optional[str] = None,
        blocks: Optional[List[Dict[str, Any]]] = None,
        block_type: Optional[str] = None,
        file_path: Optional[str] = None  # 新增参数
    ) -> str:
        """生成专门处理表格格式的 Python 代码"""
        
        # 如果有 blocks 且有文件路径，使用基于样本的动态生成模式
        if blocks and file_path:
            logger.info(f"📊 [表格 Agent] 检测到 Block 模式，将从 {file_path} 读取样本进行动态生成...")
            return self._generate_dynamic_block_code(blocks, file_path, block_type or "Table")

        # 回退到旧模式（如果不满足上述条件）
        logger.warning("⚠️ [表格 Agent] 缺少 Block 信息或文件路径，回退到通用模板模式")
        # ... (旧的 generate 逻辑可以保留作为 fallback，或者直接报错)
        # 这里简单返回一个基础模板以防崩溃
        return self._generate_single_iteration_code([], "Table", samples=["(无样本数据)"])

    def _read_block_samples(self, file_path: str, blocks: List[Dict[str, Any]], max_samples: int = 3) -> List[str]:
        """从文件中读取 Block 的实际文本内容作为样本"""
        samples = []
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
                
            # 挑选几个代表性的 block (例如第一个，中间一个，最后一个)
            # 或者直接取前 max_samples 个
            selected_blocks = blocks[:max_samples]
            
            for block in selected_blocks:
                start = block.get('start_line', 0)
                end = block.get('end_line', 0)
                # 提取文本，保留换行符
                block_text = "".join(lines[start:end])
                if block_text.strip():
                    samples.append(block_text)
                    
        except Exception as e:
            logger.error(f"读取文件样本失败: {e}")
            
        return samples

    def _generate_dynamic_block_code(self, blocks: List[Dict[str, Any]], file_path: str, block_type: str) -> str:
        """基于真实样本动态生成代码，并包含 Critic 循环"""
        
        # 1. 读取样本
        samples = self._read_block_samples(file_path, blocks)
        if not samples:
            logger.error("无法读取任何样本，生成可能失败")
            samples = ["(无法读取文件内容)"]

        max_iterations = 3
        threshold_score = 85
        best_code: Optional[str] = None
        best_score = 0
        current_code = ""
        critic_feedback = ""

        for iteration in range(max_iterations):
            logger.info(f"🔄 [表格 Agent] 动态生成迭代 {iteration + 1}/{max_iterations}")
            
            # 2. 生成/修正代码
            if iteration == 0:
                # 初次生成
                current_code = self._llm_generate_initial_code(samples, block_type)
            else:
                # 基于反馈修正
                current_code = self._llm_fix_code(current_code, critic_feedback, samples)

            # 3. 评判代码
            # 注意：这里的 evaluate 只是静态检查，无法真正运行代码因为没有环境
            # 但我们可以让 Critic 检查代码逻辑是否符合样本特征
            evaluation = self.critic.evaluate({"code": current_code}, blocks=blocks, block_type=block_type)
            score = evaluation.get("score", 0)
            suggestions = evaluation.get("suggestions", [])
            critic_feedback = "; ".join(suggestions)

            logger.info(f"📊 [表格 Agent] 评分: {score}, 建议: {critic_feedback}")

            if score > best_score:
                best_score = score
                best_code = current_code

            if score >= threshold_score:
                logger.info("✓ [表格 Agent] 评分达标，停止迭代")
                break
        
        return best_code or current_code

    def _llm_generate_initial_code(self, samples: List[str], block_type: str) -> str:
        """让 LLM 根据样本生成初始代码"""
        
        sample_text = "\n\n".join([f"--- SAMPLE {i+1} ---\n{s}\n------------------" for i, s in enumerate(samples)])
        
        system_prompt = """你是一个 Python 专家。你的任务是编写一个解析特定格式表格的函数。
该函数必须能够处理不规则的 ASCII 表格、多行表头、合并单元格等复杂情况。
"""
        user_prompt = f"""
请编写一个 Python 函数 `process_table_block(content: str) -> Dict[str, Any] | None`。

### 输入数据样本
以下是该类日志文件中 `Table` 块的真实样本。请仔细观察分隔符、表头结构、数据行特征。

{sample_text}

### 要求
1. **输入**: `content` 字符串，包含一个完整的表格块。
2. **输出**: 返回一个字典，格式必须严格遵守：
   ```python
   {{
       "blockType": "Table",
       "headers": ["列名1", "列名2", ...],  # 字符串列表
       "rows": [
           {{ "列名1": "值1", "列名2": "值2", ... }},
           ...
       ]
   }}
````

如果块中不包含有效数据，返回 `None`。

3.  **关键解析逻辑**:

      - **表头识别**: 观察样本中的分隔符（如 `+===+` 或 `+---+`）。通常分隔符上方的文本是表头，下方是数据。
      - **多行表头**: 如果表头跨越多行（如 Sample 中所示），请合并它们（例如使用 `/` 连接），不要丢失信息。
      - **表头与数据分离**: 这是一个常见错误点。绝对不要把第一行数据误认为是表头，也不要把数字误认为是表头。利用分隔符（如 `=` 组成的线）来区分。
      - **空值处理**: 填补缺失的单元格。

4.  **代码结构**:

      - 必须包含 `import` 语句。
      - 必须包含 `process_table_block` 函数定义。
      - 只输出 Python 代码，不要输出 Markdown 标记。

请开始编写代码：
"""
messages = [
SystemMessage(content=system\_prompt),
HumanMessage(content=user\_prompt)
]

```
    response = self.llm.invoke(messages)
    return clean_code_response(response.content)

def _llm_fix_code(self, previous_code: str, feedback: str, samples: List[str]) -> str:
    """让 LLM 根据反馈修正代码"""
    sample_text = "\n\n".join([f"--- SAMPLE {i+1} ---\n{s}\n------------------" for i, s in enumerate(samples)])
    
    user_prompt = f"""
```

我之前的代码在解析这些表格样本时可能存在问题。

### 真实样本

{sample\_text}

### 之前的代码

```python
{previous_code}
```

### 改进建议 (Critic Feedback)

{feedback}

### 任务

请重写 `process_table_block` 函数。
特别注意修复上述问题。确保能正确区分表头和数据行（不要把数据当表头），并正确处理列对齐。
只输出修正后的 Python 代码。
"""
messages = [
SystemMessage(content="你是一个 Python 代码修复专家。"),
HumanMessage(content=user\_prompt)
]

```
    response = self.llm.invoke(messages)
    return clean_code_response(response.content)

# 为了兼容性保留旧方法，但不再使用
def _generate_single_iteration_code(self, *args, **kwargs):
    return "" 
```

```

### 修改说明

1.  **动态样本注入**：新的 `_read_block_samples` 方法会真正去读取用户上传的文件（如 `FQCJFS_....rpt`），提取出具体的 Table 文本块。
2.  **视觉感知**：在 Prompt 中直接嵌入了 `sample_text`。这样 LLM 就能看到 `+===+` 分隔符，看到 `Zpvw(Qpi)` 这样的多行表头结构。它会根据这些视觉特征编写 `re.split` 或行处理逻辑，而不是套用死板的模板。
3.  **Prompt 工程**：我在 Prompt 中特别强调了“表头与数据分离”和“多行表头”的处理，这正是你遇到的痛点。
4.  **闭环反馈**：现在 `iteration` 循环是有意义的。如果 Critic 发现代码有问题（比如输出格式不对），它会生成反馈，`_llm_fix_code` 会把反馈喂给 LLM 进行修正。

请应用上述两个文件的修改，然后重新运行你的 Agent。你会发现生成的 `table_script.py` 将会包含针对你那份特定 `.rpt` 文件的定制解析逻辑（例如识别 `=` 号分隔线来区分表头），从而大幅提高准确率。
```