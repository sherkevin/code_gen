# 脚本生成与合并机制说明

## 0. 输入格式指南系统

### 0.1 概述

系统为每个Agent提供了专门的输入格式指南（`input.md`），用于指导Agent识别和处理特定格式的输入。这些指南在Agent运行时自动加载并集成到system prompt中。

### 0.2 指南位置

```
templates/agents/
├── analyzer/
│   └── input.md          # 分析Agent输入格式规范（包含所有格式类型）
├── tabular/
│   ├── input.md          # 表格Agent输入格式规范
│   └── output.json       # 表格Agent输出格式示例
├── kv/
│   ├── input.md          # 键值对Agent输入格式规范
│   └── output.json       # KV Agent输出格式示例
└── description/
    ├── input.md          # 描述性Agent输入格式规范
    └── output.json       # 描述性Agent输出格式示例
```

### 0.3 关键优化

#### 分析Agent优化
- **天然Section分割线识别**：识别由`+`和`-`组成的水平线（如`+-------------------------------+`）作为section边界
- **格式块识别**：根据格式特征识别KeyValues、Table、DescriptiveText块
- **改进的键值对检测**：支持包含方括号、空格等特殊字符的键名（如 `Gqnf[aq]`）
- **标题行合并**：识别以冒号结尾的标题行，自动合并到后续键值对块中

#### 表格Agent优化
- **嵌套表头处理**：识别多级嵌套表头，使用`/`分隔符拼接不同层级的表头
- **表头数据分隔**：正确识别`=`分隔线，不将其误识别为两个表格
- **跨列表头识别**：识别跨列的表头单元格

### 0.4 指南集成

每个Agent在LLM调用时自动加载对应的`input.md`和`output.json`：

```python
def _load_input_guide() -> str:
    """加载输入格式指南"""
    current_file = Path(__file__).resolve()
    guide_path = current_file.parent.parent.parent / "templates" / "agents" / "{agent_name}" / "input.md"
    return guide_path.read_text(encoding="utf-8")

def _load_output_example() -> str:
    """加载输出格式示例"""
    current_file = Path(__file__).resolve()
    output_path = current_file.parent.parent.parent / "templates" / "agents" / "{agent_name}" / "output.json"
    return output_path.read_text(encoding="utf-8")

# 在Agent的LLM调用中
system_prompt = f"""{BASE_SYSTEM_PROMPT}

## 输入格式规范
{input_guide}

## 期望的输出格式示例
生成的代码应该输出符合以下JSON格式的数据：

```json
{output_example}
```

**重要要求**：
- 必须严格按照上述格式输出JSON
- [具体格式要求...]
"""
```

### 0.5 输出格式示例系统

系统为每个专用Agent提供了输出格式示例文件（`output.json`），用于指导LLM生成符合格式要求的代码：

- **`tabular/output.json`**：表格输出格式示例，包含嵌套表头格式
- **`kv/output.json`**：键值对输出格式示例，包含多种值类型
- **`description/output.json`**：描述性文本输出格式示例

这些示例文件在代码生成时自动加载并集成到system prompt中，作为Few-shot示例指导LLM生成代码。

## 1. 核心问题回答

**Q: 现在三份针对不同类型的脚本是怎么合并的，由谁合并？**

**A: 系统采用块拆分架构，为每个blockType生成一个通用处理函数脚本，然后由ScriptMerger合并。合并后的脚本包含split_block函数（用于运行时动态识别块）和各类型的处理函数。运行时调用split_block函数生成blocks_config，然后根据每个块的配置调用对应的通用函数。**

**Q: 生成的转换器脚本可以处理哪些文件？**

**A: 生成的转换器脚本可以处理同一类文件格式的所有文件（长度不同但格式相同）。每个输入文件代表一类文件格式，split_block函数基于该类文件的格式规则动态识别块，因此可以处理该类文件的所有文件。**

## 2. 当前工作机制 - 块拆分架构

### 2.1 工作流程

```mermaid
graph TB
    A[AnalyzerAgent<br/>分析文件结构] --> B[Split Blocks<br/>拆分文件为格式块<br/>保存blocks JSON]
    B --> C[Group Blocks<br/>按blockType分组]
    C --> D[Generate<br/>为每个blockType生成脚本]
    D --> E1[TabularAgent<br/>生成process_table_block]
    D --> E2[KVAgent<br/>生成process_keyvalues_block]
    D --> E3[DescriptionAgent<br/>生成process_descriptivetext_block]
    E1 --> F[Merge Scripts<br/>合并脚本<br/>读取blocks JSON]
    E2 --> F
    E3 --> F
    F --> G[生成convert_to_json<br/>根据blocks JSON调用函数]
    
    style A fill:#e1f5ff
    style B fill:#e1f5ff
    style C fill:#e1f5ff
    style D fill:#fff4e1
    style F fill:#fff4e1
    style G fill:#e1ffe1
```

### 2.2 关键代码位置

**工作流节点** (`workflow.py`):
```python
# 1. 块拆分节点
def split_blocks_node(analyzer):
    blocks_result = analyzer.split_into_blocks(file_path)
    # 生成split_block函数
    split_block_code = blocks_result.get("split_block_code", "")
    # 保存split_block函数到converters/tmp/run_{timestamp}_{filename}/split_block_script.py
    split_block_script_path = tmp_dir / "split_block_script.py"
    with open(split_block_script_path, "w") as f:
        f.write(split_block_code)
    # 保存blocks JSON到log/run_{timestamp}_{filename}/blocks.json（用于参考）
    blocks_json_path = log_dir / "blocks.json"
    json.dump(blocks_result, f)

# 2. 代码生成节点
def generate_node(...):
    for block_type, blocks in grouped_blocks.items():
        agent = get_agent_for_type(block_type)
        # 生成一个通用函数（不是每个block一个函数）
        generated_code = agent.generate(blocks=blocks, block_type=block_type)
        # 保存到converters/tmp/run_{timestamp}_{filename}/{blockType}_script.py

# 3. 脚本合并节点
def merge_node():
    # 读取split_block脚本路径
    split_block_script_path = state.get("split_block_script_path")
    # 合并脚本（传入split_block脚本路径）
    merged_code = merge_scripts(generated_scripts, split_block_script_path)
```

**脚本合并工具** (`script_merger.py`):
- `merge_scripts()`: 合并多个脚本和split_block函数
- `_generate_main_converter()`: 生成主转换函数，运行时调用split_block函数动态生成blocks_config，然后调用对应函数

## 3. 块拆分与脚本合并机制

### 3.1 块拆分机制

系统将文件拆分为格式块，每个块包含：
- `id`: 全局唯一的块ID（从1开始递增）
- `blockType`: 块类型（KeyValues、Table、DescriptiveText）
- `start_line`: 起始行号（1-based）
- `end_line`: 结束行号（1-based）
- `section_metadata`: section元信息（section_id, section_title等）

**块拆分流程**：
1. 识别section边界（天然分割线：`+-------------------------------+`）
2. 识别格式块（根据格式特征）
3. 保存blocks JSON到`converters/tmp/blocks_{timestamp}.json`

### 3.2 代码生成机制

**每个类型一个函数**：
- TabularAgent生成：`process_table_block(lines, start_line, end_line)`
- KVAgent生成：`process_keyvalues_block(lines, start_line, end_line)`
- DescriptionAgent生成：`process_descriptivetext_block(lines, start_line, end_line)`

**不再为每个block生成单独的函数**，而是生成一个通用函数，多次调用。

### 3.3 脚本合并机制

**合并流程**：
1. 读取所有生成的脚本（`converters/tmp/{blockType}_{timestamp}.py`）
2. 提取公共函数和块特定函数
3. **读取blocks JSON**（`converters/tmp/blocks_{timestamp}.json`）
4. 生成主转换函数`convert_to_json()`：
   ```python
   # 读取blocks JSON
   with open(blocks_json_path, "r") as f:
       blocks_result = json.load(f)
   blocks = blocks_result.get("blocks", [])
   
   # 根据每个块的配置调用对应函数
   for block_config in blocks_config:
       block_type = block_config["block_type"]
       start_line = block_config["start_line"]
       end_line = block_config["end_line"]
       
       # 调用对应的通用函数
       if block_type == "Table":
           result = process_table_block(all_lines, start_line, end_line)
       elif block_type == "KeyValues":
           result = process_keyvalues_block(all_lines, start_line, end_line)
       # ...
   ```

### 3.4 文件结构

**临时文件**（`converters/tmp/`）：
- `blocks_{timestamp}.json`: 块配置JSON文件
- `table_{timestamp}.py`: Table块处理脚本
- `keyvalues_{timestamp}.py`: KeyValues块处理脚本
- `descriptivetext_{timestamp}.py`: DescriptiveText块处理脚本

**最终输出**：
- `converters/by_name/{filename}/{filename}_converter_v{N}.py`: 合并后的最终脚本

## 4. 优势

### 4.1 设计优势

1. **模块化**：每个Agent专注于一种格式的优化
2. **可扩展**：易于添加新的块类型
3. **灵活性**：根据blocks JSON动态调用函数
4. **可维护**：代码结构清晰，易于调试

### 4.2 技术优势

1. **避免代码重复**：公共函数只生成一次
2. **精确控制**：根据每个块的精确位置（start_line, end_line）处理
3. **类型安全**：每个类型有专门的处理函数
4. **易于测试**：可以单独测试每个类型的处理函数

