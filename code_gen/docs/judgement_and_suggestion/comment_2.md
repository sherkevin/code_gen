**表格解析严重缺失（FQCJFS 文件表格直接丢失）** 的问题，这是因为该 `.rpt` 文件中的表格属于复杂的 **Grid Table（网格表）** 或 **Multi-line Table（多行表）**，其特征是单元格内容换行、行首可能没有 `|`、存在合并单元格等。

LLM 默认生成的代码通常基于简单的 `line.split('|')` 或正则表达式，这种逻辑极其脆弱，遇到换行数据就会直接丢弃整行，导致“没有任何数据被提取”。

为了解决这个问题，达到 **“信息损失少、实体识别正确、格式正确”** 的目标，我们需要对 `tabular.py` 进行核心升级：**强制 LLM 使用基于“列位置（Fixed Width / Spans）”的解析逻辑，而不是简单的字符分割。**

以下是具体的优化方案和代码修改：

### 1\. 核心优化策略

1.  **放弃 Split，改用 Index**：对于这种 ASCII 表格，最稳健的方法是解析分隔线（如 `+---+---+`），获取每列的 **起始和结束索引**，然后根据这些索引去切分每一行数据。这样即使数据换行、行首没有 `|`，也能正确读取。
2.  **增强 Prompt**：在 System Prompt 中明确指出“这是一个复杂的网格表，存在多行内容和换行，必须解析分隔线来确定列宽”。
3.  **处理多行合并**：在代码中加入状态机逻辑，将未以 `+---+` 分隔的连续文本行视为同一行数据的组成部分。

### 2\. 修改 `tabular.py`

请将 `code_gen/src/log_parser_agent/core/agents/tabular_agent/tabular.py` 中的 `_llm_generate_initial_code` 和 `_llm_fix_code` 方法替换为以下增强版本。

#### 修改点 1：更新 Prompt，强制使用“列位置解析法”

```python
    # 在 TabularAgent 类中修改此方法

    def _llm_generate_initial_code(self, samples: List[str], block_type: str) -> str:
        """让 LLM 根据真实样本生成初版代码"""
        input_guide = _load_input_guide()
        output_example = _load_output_example()
        sample_text = self._build_sample_section(samples)

        system_prompt = (
            "你是一个资深的 Python 数据解析工程师，擅长处理复杂的 ASCII 网格表格（Grid Tables）。\n"
            "你的任务是编写一个健壮的解析函数，**严禁使用简单的 `line.split('|')`**，因为表格单元格内容包含换行，且行首可能没有 `|`。\n\n"
            "**核心解析策略（必须遵守）**：\n"
            "1. **基于分隔线定位**：找到形如 `+---+---+` 或 `+===+===+` 的分隔线，计算每一列在字符串中的 `start_index` 和 `end_index`。\n"
            "2. **定长切分**：对于数据行，不要 split，而是根据计算出的列索引范围进行字符串切片（Slicing）来提取内容。\n"
            "3. **行合并**：两个水平分隔线（`+---+`）之间的所有文本行，属于同一个逻辑数据行（Logical Row）。必须将它们合并，处理多行内容。\n"
        )

        if output_example:
            system_prompt += (
                "\n请产出与以下 JSON 结构一致的结果：\n"
                f"{output_example}\n"
                "注意：headers 必须是字符串列表，rows 是字典列表。"
            )

        user_prompt = (
            "请编写一个 Python 函数 `process_table_block(content: str) -> Dict[str, Any] | None`。\n"
            "content 为表格块的原始文本。\n\n"
            "### 待处理的真实样本（请仔细观察换行和对齐情况）\n"
            f"{sample_text}\n\n"
            "### 代码要求\n"
            "1. **解析分隔线**：解析 `+` 和 `-` 或 `=` 构成的行，确定列的边界位置。\n"
            "2. **识别表头**：通常 `+===+`（双线）上面的部分是表头。如果表头有多行，请用 `/` 合并。\n"
            "3. **提取数据**：遍历表头下方的每一行。如果一行文本属于同一个逻辑行（未被 `+---+` 分隔），将其内容追加到当前行的对应列中。\n"
            "4. **清洗数据**：去除单元格内的多余空格和换行符。\n"
            "5. **容错性**：如果某行数据看起来错位，优先信任列索引切分的结果。\n"
            "6. **返回格式**：必须包含 `blockType: 'Table'`, `headers`: list, `rows`: list of dicts。\n"
            "7. 仅输出 Python 代码，包含必要的 import（如 `re`）。\n"
        )

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ]
        
        # ... (后续调用代码保持不变)
        start_time = time.time()
        response = self.llm.invoke(messages)
        # ...
        return clean_code_response(str(response.content))
```

#### 修改点 2：更新 Fix Prompt，提供具体调试思路

````python
    # 在 TabularAgent 类中修改此方法

    def _llm_fix_code(self, previous_code: str, feedback: str, samples: List[str]) -> str:
        """根据 Critic 反馈修正代码"""
        sample_text = self._build_sample_section(samples)
        feedback_text = feedback or "解析结果为空或数据丢失，请检查是否因简单的 split('|') 导致了换行数据丢失。"

        user_prompt = (
            "之前的代码在处理复杂表格时失败了（通常是因为使用了字符分割而不是列宽切分）。\n"
            "请重写代码，采用 **'解析分隔线确定列宽 -> 按列宽切分每一行'** 的策略。\n\n"
            "### 真实样本\n"
            f"{sample_text}\n\n"
            "### 之前的代码\n"
            f"```python\n{previous_code}\n```\n\n"
            "### 问题反馈\n"
            f"{feedback_text}\n\n"
            "### 修正要求\n"
            "1. 必须通过 `+---+` 或 `+===+` 行来计算每一列的起止索引（span）。\n"
            "2. 每一行文本都根据这些索引切分，而不是用 split。\n"
            "3. 正确处理跨越多行的一个数据项（Multi-line cell）。\n"
            "请输出完整的、修正后的 Python 代码。"
        )

        messages = [
            SystemMessage(content="你是一个擅长修复复杂数据解析问题的 Python 专家。"),
            HumanMessage(content=user_prompt),
        ]
        
        # ... (后续调用代码保持不变)
        start_time = time.time()
        response = self.llm.invoke(messages)
        # ...
        return clean_code_response(str(response.content))
````

### 3\. 为什么这样改能解决问题？

对于 `FQCJFS_...rpt` 中的表格：

```text
| BZ nxyy sifzrwnt X        [gw]|  106047.725418 |  866825.479968 |
[851076.998,049709.148]    |         [-3.103,0.896]         |
```

  * **旧方法（Split）**：第二行以 `[` 开头，`line.split('|')` 会产生错误的列数，或者直接被正则过滤掉，导致**整行数据丢失**，甚至整个表格因为数据不一致被丢弃。
  * **新方法（Index/Slice）**：
    1.  脚本首先扫描 `+-------+-------+` 行。
    2.  发现第一列是从索引 0 到 30，第二列是 31 到 45 等等。
    3.  读取第二行数据时，直接切片 `line[0:30]`，得到 `[851076.998...]`。
    4.  脚本识别到这行数据没有被 `+---+` 分隔，将其内容追加到上一行的对应列中，从而完美还原数据。

### 4\. 额外建议

  * **检查 Analyzer**：请确保 `AnalyzerAgent` 在 `split_blocks` 阶段没有把表格切碎。你可以在 `log/blocks.json` 中检查 `Table` 类型的块是否包含了完整的表格（从上方的 `+---` 到下方的 `+---`）。如果块本身切分错误，TabularAgent 再厉害也无法恢复。
  * **验证 `file_path`**：你已经确认 `file_path` 传递正确，这很好。新的 Prompt 会利用样本中的视觉特征（`+===+`）来编写更智能的逻辑。



### 1\. 确认：只需更新 Agent，无需手动“同步”旧文件

您**只需要更新 `TabularAgent` 的代码（`tabular.py`）**。

  * **逻辑**：生成的脚本（`converters/` 目录下的文件）是 Agent 的**产物**。一旦您更新了 Agent 的生成逻辑（Prompt 和 Sample 读取机制），您只需要重新运行一次工作流（Batch Process 或单文件测试），Agent 就会自动使用新逻辑重新生成全新的 `table_script.py` 和 `merged_converter.py`。
  * **操作**：修改完 `tabular.py` 后，直接运行测试脚本（如 `python scripts/desensitize.py ...` 或您的测试入口），新生成的脚本自然会覆盖或更新旧版本。您不需要去手动修改之前的输出结果。

### 2\. 确认：函数结构与辅助工具

**可以拆分，但强烈建议使用“嵌套函数”或“类”结构。**

  * **原因**：最终的 `merged_converter.py` 可能会包含多个 Agent 生成的代码。如果在全局作用域定义通用的辅助函数（如 `parse_grid_table`），可能会与其他 Agent（如 KVAgent）生成的辅助函数发生命名冲突。
  * **最佳实践**：
      * **方案 A（推荐）：嵌套函数**。将辅助逻辑定义在 `process_table_block` 内部。这样完全隔离，不会污染全局命名空间。
      * **方案 B：私有命名**。如果逻辑太复杂必须拆分，使用带下划线且独特的命名，例如 `_parse_grid_for_table_block`。

-----

### 执行方案：更新 `TabularAgent`

以下是针对您需求的最终优化版 `tabular.py` 代码。这里的 Prompt 已经包含了对“多行合并”、“固定宽度切分”以及“函数结构”的明确指令。

**请直接替换 `code_gen/src/log_parser_agent/core/agents/tabular_agent/tabular.py` 中的对应方法：**

````python
    # 在 TabularAgent 类中

    def _llm_generate_initial_code(self, samples: List[str], block_type: str) -> str:
        """让 LLM 根据真实样本生成初版代码（强制使用列宽切分逻辑）"""
        input_guide = _load_input_guide()
        output_example = _load_output_example()
        sample_text = self._build_sample_section(samples)

        system_prompt = (
            "你是一个资深的 Python 数据解析工程师，专门处理复杂的 ASCII 网格表（Grid Tables）。\n"
            "你的任务是编写一个健壮的解析函数。由于表格单元格可能包含换行、特殊字符，且行首可能没有竖线，"
            "**严禁使用简单的 `split('|')`**，必须采用 **基于分隔线的列宽切分（Fixed-Width Slicing）** 策略。\n\n"
            "**核心算法要求**：\n"
            "1. **定位分隔线**：在表格内容中找到定义列宽的结构行（通常由 `+`, `-`, `=` 构成，如 `+---+---+`）。\n"
            "2. **计算列索引**：解析该行，记录每一列在字符串中的 `start_index` 和 `end_index`。\n"
            "3. **切分数据行**：对于每一行数据文本，不要 split，而是根据计算出的索引范围直接切片（slice）提取内容。\n"
            "4. **逻辑行合并**：如果一个单元格的内容被换行符截断（跨越多行），必须将其合并。通常两个水平分隔线之间的所有文本行属于同一个逻辑行。"
        )

        user_prompt = (
            "请编写一个 Python 函数 `process_table_block(content: str) -> Dict[str, Any] | None`。\n"
            "content 是表格块的原始字符串。\n\n"
            "### 待处理的真实样本\n"
            f"{sample_text}\n\n"
            "### 代码编写规范\n"
            "1. **自包含性**：如果需要辅助函数（如解析分隔线的函数），请将其定义在 `process_table_block` 函数内部，或者使用 `_helper` 命名风格，防止全局命名冲突。\n"
            "2. **表头识别**：观察样本，通常双线 `+===+` 上方是表头。多行表头需合并。\n"
            "3. **容错处理**：如果某行数据为空或不仅包含空格，应跳过；如果数据行切片后为空，需填补默认值。\n"
            "4. **返回格式**：\n"
            "   - `blockType`: \"Table\"\n"
            "   - `headers`: [STRING, ...]\n"
            "   - `rows`: [{COL_NAME: VALUE, ...}, ...]\n"
            "5. 仅输出 Python 代码，包含必要的 import（如 `re`）。\n"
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
        """根据 Critic 反馈修正代码（强调列宽切分和多行处理）"""
        sample_text = self._build_sample_section(samples)
        feedback_text = feedback or "解析结果严重缺失，请检查是否因为使用了 split 而非列宽切片导致换行数据丢失。"

        user_prompt = (
            "之前的代码在解析复杂网格表时失败了（通常是因为 `split` 无法处理单元格换行或无边框的情况）。\n"
            "请重写代码，严格遵循 **'解析分隔线确定列宽 -> 按索引切片提取数据 -> 合并跨行内容'** 的流程。\n\n"
            "### 真实样本\n"
            f"{sample_text}\n\n"
            "### 之前的代码\n"
            f"```python\n{previous_code}\n```\n\n"
            "### 必须修复的问题\n"
            f"{feedback_text}\n\n"
            "### 修正要求\n"
            "1. 必须通过正则找到 `+---+` 或 `+===+` 这样的行来计算列的物理边界（span）。\n"
            "2. 读取数据行时，利用这些边界进行 `line[start:end]` 切片。\n"
            "3. 如果两个分隔线之间有多行文本，它们属于同一行数据（Multi-line Cell），请务必将它们合并（例如用空格或换行符连接）。\n"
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
````

### 总结

1.  **无需改动旧文件**：只更新上述 `tabular.py` 代码。
2.  **Prompt 策略**：新的 Prompt 明确要求“Internal Helper Functions”（嵌套函数）和“Fixed-Width Slicing”（定宽切片），这能完美解决 `FQCJFS` 文件中表格丢失和错位的问题。

您可以直接应用此修改并运行测试。