# 评判器协作文档

## 概述

本文档指导协作者如何实现评判器（Critic）功能。评判器系统采用分布式架构，每个Agent都有自己的评判器，用于在迭代过程中评估和优化输出质量。

## 评判器架构

系统包含以下评判器：

1. **AnalyzerCritic** - 评估块拆分结果的质量
2. **TabularCritic** - 评估表格代码生成的质量
3. **KVCritic** - 评估键值对代码生成的质量
4. **DescriptionCritic** - 评估描述性文本代码生成的质量
5. **CriticAgent** - 全局评判器，评估最终合并后的完整代码

## 工作流集成

评判器已经集成到工作流中，协作者**无需修改工作流代码**，只需要实现评判器的`evaluate`方法即可。

### 迭代优化流程

每个Agent在关键阶段都会调用自己的评判器进行迭代优化：

```python
# 迭代优化示例（已集成在工作流中）
for iteration in range(max_iterations):  # 最多3次
    # 生成/拆分
    result = agent.generate_or_split(...)
    
    # 调用评判器评估
    evaluation = agent.critic.evaluate(result, ...)
    score = evaluation.get("score", 0)
    suggestions = evaluation.get("suggestions", [])
    
    # 如果评分达到阈值，停止迭代
    if score >= threshold_score:  # 80分
        return result
    
    # 否则根据建议调整后继续迭代
```

## 各Agent评判器实现位置

### 1. AnalyzerCritic

**文件位置**: `src/log_parser_agent/core/agents/analyzer_agent/critic.py`

**类名**: `AnalyzerCritic`

**接口定义**:
```python
class AnalyzerCritic:
    def __init__(self):
        """初始化评判器"""
        pass
    
    def evaluate(self, result: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """
        评估块拆分结果的质量
        
        Args:
            result: 块拆分结果，包含blocks列表
            **kwargs: 其他参数，可能包含：
                - file_path: str - 原始文件路径
                - blocks: List[Dict] - 块列表（与result中的blocks相同）
        
        Returns:
            {
                "score": int,  # 0-100的评分
                "suggestions": List[str],  # 改进建议列表
                "details": Dict[str, Any]  # 详细信息
            }
        """
        pass
```

**调用位置**: `src/log_parser_agent/core/agents/analyzer_agent/analyzer.py` 的 `split_into_blocks` 方法中

**调用方式**:
```python
evaluation = self.critic.evaluate(blocks_result, file_path=file_path)
```

**输入数据来源**: 
- `result` 参数包含块拆分结果，格式如下：
  ```json
  {
    "blocks": [
      {
        "blockType": "KeyValues" | "Table" | "DescriptiveText",
        "id": int,
        "start_line": int,
        "end_line": int,
        "section_metadata": {...},
        "content": str
      },
      ...
    ],
    "total_blocks": int,
    "file_path": str
  }
  ```
- `kwargs` 可能包含：
  - `file_path`: str - 原始文件路径，可用于读取原始文件进行对比验证
- **Agent的输入输出JSON位置**（可通过`log_dir`获取）：
  - `log/run_{timestamp}_{filename}/split_blocks_input.json` - 块拆分节点的输入
  - `log/run_{timestamp}_{filename}/split_blocks_output.json` - 块拆分节点的输出（包含blocks结果）
  - `log/run_{timestamp}_{filename}/blocks.json` - **完整的块拆分结果（推荐读取此文件）**
- **中间代码位置**（可通过`tmp_dir`获取）：
  - `converters/tmp/run_{timestamp}_{filename}/split_block_script.py` - 生成的split_block函数脚本

**评估建议**:
- 块类型识别准确性（KeyValues、Table、DescriptiveText是否正确）
- 块边界合理性（start_line和end_line是否合理）
- 块完整性（是否有遗漏或重复）
- 块内容质量（content是否完整）

---

### 2. TabularCritic

**文件位置**: `src/log_parser_agent/core/agents/tabular_agent/critic.py`

**类名**: `TabularCritic`

**接口定义**:
```python
class TabularCritic:
    def __init__(self):
        """初始化评判器"""
        pass
    
    def evaluate(self, result: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """
        评估表格代码生成的质量
        
        Args:
            result: 生成的代码字符串或相关结果，格式为 {"code": str}
            **kwargs: 其他参数，可能包含：
                - blocks: List[Dict] - 相关的Table块列表
                - block_type: str - 块类型（"Table"）
                - file_path: str - 原始文件路径
        
        Returns:
            {
                "score": int,  # 0-100的评分
                "suggestions": List[str],  # 改进建议列表
                "details": Dict[str, Any]  # 详细信息
            }
        """
        pass
```

**调用位置**: `src/log_parser_agent/core/agents/tabular_agent/tabular.py` 的 `_generate_block_based_code` 方法中

**调用方式**:
```python
evaluation = self.critic.evaluate({"code": generated_code}, blocks=blocks, block_type=block_type)
```

**输入数据来源**:
- `result["code"]` - 生成的Python代码字符串（`process_table_block`函数）
- `kwargs` 可能包含：
  - `blocks`: List[Dict] - 相关的Table块列表
  - `block_type`: str - 块类型（"Table"）
  - `file_path`: str - 原始文件路径
- **Agent的输入输出JSON位置**（可通过`log_dir`获取）：
  - `log/run_{timestamp}_{filename}/table_agent_input.json` - TabularAgent的输入（包含Table块列表、块摘要等）
  - `log/run_{timestamp}_{filename}/table_agent_output.json` - TabularAgent的输出（包含生成的脚本路径、代码长度、代码预览等）
- **中间代码位置**（可通过`tmp_dir`获取）：
  - `converters/tmp/run_{timestamp}_{filename}/table_script.py` - **生成的表格处理脚本（推荐读取此文件获取完整代码）**

**评估建议**:
- 代码语法正确性
- 表头识别逻辑的准确性
- 数据行解析的正确性
- 嵌套表头处理（如果适用）
- 输出JSON格式的正确性
- 代码可读性和可维护性

---

### 3. KVCritic

**文件位置**: `src/log_parser_agent/core/agents/kv_agent/critic.py`

**类名**: `KVCritic`

**接口定义**:
```python
class KVCritic:
    def __init__(self):
        """初始化评判器"""
        pass
    
    def evaluate(self, result: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """
        评估键值对代码生成的质量
        
        Args:
            result: 生成的代码字符串或相关结果，格式为 {"code": str}
            **kwargs: 其他参数，可能包含：
                - blocks: List[Dict] - 相关的KeyValues块列表
                - block_type: str - 块类型（"KeyValues"）
                - file_path: str - 原始文件路径
        
        Returns:
            {
                "score": int,  # 0-100的评分
                "suggestions": List[str],  # 改进建议列表
                "details": Dict[str, Any]  # 详细信息
            }
        """
        pass
```

**调用位置**: `src/log_parser_agent/core/agents/kv_agent/kv.py` 的 `_generate_block_based_code` 方法中

**调用方式**:
```python
evaluation = self.critic.evaluate({"code": generated_code}, blocks=blocks, block_type=block_type)
```

**输入数据来源**:
- `result["code"]` - 生成的Python代码字符串（`process_keyvalues_block`函数）
- `kwargs` 可能包含：
  - `blocks`: List[Dict] - 相关的KeyValues块列表
  - `block_type`: str - 块类型（"KeyValues"）
  - `file_path`: str - 原始文件路径
- **Agent的输入输出JSON位置**（可通过`log_dir`获取）：
  - `log/run_{timestamp}_{filename}/kv_agent_input.json` - KVAgent的输入（包含KeyValues块列表、块摘要等）
  - `log/run_{timestamp}_{filename}/kv_agent_output.json` - KVAgent的输出（包含生成的脚本路径、代码长度、代码预览等）
- **中间代码位置**（可通过`tmp_dir`获取）：
  - `converters/tmp/run_{timestamp}_{filename}/kv_script.py` - **生成的键值对处理脚本（推荐读取此文件获取完整代码）**

**评估建议**:
- 代码语法正确性
- 键值对解析逻辑的准确性
- 特殊字符处理（如方括号、空格等）
- 多行值处理
- 输出JSON格式的正确性
- 代码可读性和可维护性

---

### 4. DescriptionCritic

**文件位置**: `src/log_parser_agent/core/agents/description_agent/critic.py`

**类名**: `DescriptionCritic`

**接口定义**:
```python
class DescriptionCritic:
    def __init__(self):
        """初始化评判器"""
        pass
    
    def evaluate(self, result: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """
        评估描述性文本代码生成的质量
        
        Args:
            result: 生成的代码字符串或相关结果，格式为 {"code": str}
            **kwargs: 其他参数，可能包含：
                - blocks: List[Dict] - 相关的DescriptiveText块列表
                - block_type: str - 块类型（"DescriptiveText"）
                - file_path: str - 原始文件路径
        
        Returns:
            {
                "score": int,  # 0-100的评分
                "suggestions": List[str],  # 改进建议列表
                "details": Dict[str, Any]  # 详细信息
            }
        """
        pass
```

**调用位置**: `src/log_parser_agent/core/agents/description_agent/description.py` 的 `_generate_block_based_code` 方法中

**调用方式**:
```python
evaluation = self.critic.evaluate({"code": generated_code}, blocks=blocks, block_type=block_type)
```

**输入数据来源**:
- `result["code"]` - 生成的Python代码字符串（`process_descriptivetext_block`函数）
- `kwargs` 可能包含：
  - `blocks`: List[Dict] - 相关的DescriptiveText块列表
  - `block_type`: str - 块类型（"DescriptiveText"）
  - `file_path`: str - 原始文件路径
- **Agent的输入输出JSON位置**（可通过`log_dir`获取）：
  - `log/run_{timestamp}_{filename}/descriptivetext_agent_input.json` - DescriptionAgent的输入（包含DescriptiveText块列表、块摘要等）
  - `log/run_{timestamp}_{filename}/descriptivetext_agent_output.json` - DescriptionAgent的输出（包含生成的脚本路径、代码长度、代码预览等）
- **中间代码位置**（可通过`tmp_dir`获取）：
  - `converters/tmp/run_{timestamp}_{filename}/descriptivetext_script.py` - **生成的描述性文本处理脚本（推荐读取此文件获取完整代码）**

**评估建议**:
- 代码语法正确性
- 文本提取逻辑的准确性
- 格式保留（换行、空格等）
- 段落识别和处理
- 输出JSON格式的正确性
- 代码可读性和可维护性

---

## 全局评判器（CriticAgent）

### 5. CriticAgent

**文件位置**: `src/log_parser_agent/core/agents/critic_agent/critic.py`

**类名**: `CriticAgent`

**接口定义**:
```python
class CriticAgent:
    def __init__(self, llm: BaseChatModel, threshold: float = 80.0):
        """
        初始化Critic Agent
        
        Args:
            llm: 语言模型实例（可选，如果使用LLM进行评估）
            threshold: 质量阈值（默认80分）
        """
        pass
    
    def evaluate(
        self,
        code: str,
        test_file_path: Optional[str] = None,
        previous_score: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        评估最终合并后的完整代码质量
        
        Args:
            code: 合并后的完整Python代码字符串
            test_file_path: 测试文件路径（原始文件路径）
            previous_score: 上一次的评分（用于对比改进）
        
        Returns:
            {
                "score": float,  # 0-100的评分
                "feedback": Dict[str, str],  # 反馈字典
                    {
                        "overall": str,  # 整体评价
                        "table": str,  # 表格处理部分评价（如果有）
                        "kv": str,  # 键值对处理部分评价（如果有）
                        "description": str  # 描述性文本处理部分评价（如果有）
                    }
                "feedback_markdown": str,  # Markdown格式的完整反馈
                "meets_threshold": bool,  # 是否达到质量阈值
                "suggestions": List[str],  # 改进建议列表
                "validation_result": Dict[str, Any],  # 验证结果
                "improvement": Optional[float]  # 相比上一次的改进（如果有）
            }
        """
        pass
```

**调用位置**: 全局评判器目前通过 `critic_cli.py` CLI工具使用，未来可能集成到工作流中

**调用方式**:
```python
critic = CriticAgent(llm)
evaluation = critic.evaluate(code, test_file_path=file_path)
```

**输入数据来源**:
- `code` - 合并后的完整转换器代码（`merged_converter.py`）
- `test_file_path` - 原始文件路径
- 合并后的代码保存在 `converters/tmp/run_{timestamp}_{filename}/merged_converter.py`
- 验证结果保存在 `log/run_{timestamp}_{filename}/validate_output.json`

**评估建议**:
- 整体代码质量（语法、结构、逻辑）
- 各模块（Table、KV、Description）的代码质量
- 代码执行结果验证
- 输出JSON格式验证
- 格式识别准确性（如表格是否被正确识别）
- 代码可维护性和可扩展性

**反馈使用**: 评估结果中的`feedback_markdown`可以保存为Markdown文件，通过`critic_cli.py`工具用于优化代码。

---

## 运行时文件结构

每次运行系统时，会创建两个唯一的目录来保存中间结果：

### 目录结构

**运行ID格式**: `run_{timestamp}_{filename}`

例如：`run_20251118_181741_FQGINE_DidnSidn_VofnChens_39540294_493204`

### 1. 中间代码目录 (`converters/tmp/`)

**路径**: `converters/tmp/run_{timestamp}_{filename}/`

**用途**: 保存每次运行生成的中间代码脚本文件

**包含的文件**:
- `split_block_script.py` - split_block函数脚本（用于运行时动态识别块）
- `table_script.py` - 表格处理脚本（包含`process_table_block`函数）
- `kv_script.py` - 键值对处理脚本（包含`process_keyvalues_block`函数）
- `descriptivetext_script.py` - 描述性文本处理脚本（包含`process_descriptivetext_block`函数）
- `merged_converter.py` - 合并后的完整转换器脚本（包含所有处理函数和split_block函数）

**文件含义**:
- 这些脚本是Agent生成的中间产物，用于处理特定类型的块
- `split_block_script.py`是AnalyzerAgent生成的，用于运行时动态识别文件中的块
- 其他脚本是各专用Agent生成的，每个脚本包含一个通用的处理函数
- `merged_converter.py`是最终合并后的脚本，可以独立运行转换文件

### 2. 输入输出JSON目录 (`log/`)

**路径**: `log/run_{timestamp}_{filename}/`

**用途**: 保存每个Agent和节点的输入输出JSON文件，用于调试和Critic评估

**包含的文件**:

#### 分析阶段
- `analyze_input.json` - AnalyzerAgent的输入（包含文件路径等）
- `analyze_output.json` - AnalyzerAgent的输出（包含分析结果、路由决策等）

#### 块拆分阶段
- `split_blocks_input.json` - 块拆分节点的输入
- `split_blocks_output.json` - 块拆分节点的输出（包含块数量、摘要等）
- `blocks.json` - **完整的块拆分结果**（包含所有块的详细信息，这是AnalyzerCritic的主要输入）

#### 块分组阶段
- `group_blocks_input.json` - 块分组节点的输入
- `group_blocks_output.json` - 块分组节点的输出（按类型分组的块统计）

#### 代码生成阶段
- `generate_input.json` - 代码生成节点的输入
- `generate_output.json` - 代码生成节点的总体输出
- `table_agent_input.json` - TabularAgent的输入（包含Table块列表、块摘要等）
- `table_agent_output.json` - TabularAgent的输出（包含生成的脚本路径、代码长度、代码预览等）
- `kv_agent_input.json` - KVAgent的输入（包含KeyValues块列表、块摘要等）
- `kv_agent_output.json` - KVAgent的输出（包含生成的脚本路径、代码长度、代码预览等）
- `descriptivetext_agent_input.json` - DescriptionAgent的输入（包含DescriptiveText块列表、块摘要等）
- `descriptivetext_agent_output.json` - DescriptionAgent的输出（包含生成的脚本路径、代码长度、代码预览等）

#### 脚本合并阶段
- `merge_input.json` - 脚本合并节点的输入
- `merge_output.json` - 脚本合并节点的输出（包含合并后的代码路径、长度、预览等）

#### 验证阶段
- `validate_input.json` - 验证节点的输入
- `validate_output.json` - 验证节点的输出（包含验证结果、错误信息等）

#### 对话记录
- `conversations.json` - 所有Agent与LLM的对话记录（包含完整的对话历史）

**评判器可以读取这些JSON文件来获取完整的上下文信息**。

---

## Critic数据获取指南

### 如何获取log_dir和tmp_dir路径

Critic的`evaluate`方法可以通过`kwargs`获取运行时的目录路径。虽然当前实现中这些路径可能不会自动传递，但协作者可以通过以下方式获取：

1. **从环境变量或配置文件读取**（如果系统支持）
2. **从kwargs中获取**（如果工作流传递了这些参数）
3. **通过文件路径推断**（从已知的JSON文件路径推断）

### 推荐的数据获取方式

#### 方式1：从kwargs获取（推荐）

如果工作流传递了`log_dir`和`tmp_dir`，可以直接使用：

```python
def evaluate(self, result: Dict[str, Any], **kwargs) -> Dict[str, Any]:
    log_dir = kwargs.get("log_dir", "")
    tmp_dir = kwargs.get("tmp_dir", "")
    
    if log_dir:
        # 读取输入输出JSON
        blocks_json_path = Path(log_dir) / "blocks.json"
        # ...
    
    if tmp_dir:
        # 读取中间代码
        script_path = Path(tmp_dir) / "table_script.py"
        # ...
```

#### 方式2：从已知文件路径推断

如果知道某个JSON文件的路径，可以推断出log_dir：

```python
def evaluate(self, result: Dict[str, Any], **kwargs) -> Dict[str, Any]:
    # 假设知道blocks.json的路径
    blocks_json_path = Path("/path/to/log/run_xxx/blocks.json")
    log_dir = blocks_json_path.parent
    tmp_dir = log_dir.parent.parent / "converters" / "tmp" / blocks_json_path.parent.name
```

#### 方式3：从result中获取文件路径推断

对于AnalyzerCritic，可以从`result`中获取`file_path`，然后查找最近的log目录：

```python
def evaluate(self, result: Dict[str, Any], **kwargs) -> Dict[str, Any]:
    file_path = kwargs.get("file_path") or result.get("file_path", "")
    if file_path:
        # 从文件路径推断log_dir（需要知道项目结构）
        # 这需要协作者根据实际部署情况实现
        pass
```

### 各Agent Critic需要读取的文件

#### AnalyzerCritic需要读取：
- `log/run_{timestamp}_{filename}/blocks.json` - **主要输入**，包含完整的块拆分结果
- `log/run_{timestamp}_{filename}/split_blocks_input.json` - 块拆分节点的输入
- `log/run_{timestamp}_{filename}/split_blocks_output.json` - 块拆分节点的输出
- `converters/tmp/run_{timestamp}_{filename}/split_block_script.py` - 生成的split_block函数（可选，用于验证生成的代码）

#### TabularCritic/KVCritic/DescriptionCritic需要读取：
- `converters/tmp/run_{timestamp}_{filename}/{block_type}_script.py` - **主要输入**，包含生成的完整代码
- `log/run_{timestamp}_{filename}/{block_type}_agent_input.json` - Agent的输入（包含块列表）
- `log/run_{timestamp}_{filename}/{block_type}_agent_output.json` - Agent的输出（包含代码预览）
- `log/run_{timestamp}_{filename}/blocks.json` - 完整的块拆分结果（可选，用于获取块的详细信息）

### 数据读取示例

```python
from pathlib import Path
import json

def evaluate(self, result: Dict[str, Any], **kwargs) -> Dict[str, Any]:
    # 获取目录路径（假设通过kwargs传递）
    log_dir = Path(kwargs.get("log_dir", ""))
    tmp_dir = Path(kwargs.get("tmp_dir", ""))
    
    # 读取blocks.json
    if log_dir:
        blocks_json_path = log_dir / "blocks.json"
        if blocks_json_path.exists():
            with open(blocks_json_path, "r", encoding="utf-8") as f:
                blocks_data = json.load(f)
                blocks = blocks_data.get("blocks", [])
    
    # 读取生成的代码
    if tmp_dir:
        script_path = tmp_dir / "table_script.py"
        if script_path.exists():
            with open(script_path, "r", encoding="utf-8") as f:
                generated_code = f.read()
    
    # 进行评估...
```

---

## 迭代机制详解

### 迭代流程概述

每个Agent在关键阶段都会进行迭代优化，通过Critic评估输出质量，并根据反馈进行调整，直到达到质量阈值或达到最大迭代次数。

### 迭代流程图

```mermaid
graph TB
    Start[开始] --> Init[初始化: iteration=0, best_result=None, best_score=0]
    Init --> Loop{iteration < max_iterations?}
    Loop -->|是| Generate[Agent生成/拆分]
    Generate --> Evaluate[Critic评估]
    Evaluate --> Score{score >= threshold?}
    Score -->|是| Success[达到阈值，停止迭代]
    Score -->|否| UpdateBest{score > best_score?}
    UpdateBest -->|是| SaveBest[保存为最佳结果]
    UpdateBest -->|否| CheckIter{还有迭代次数?}
    SaveBest --> CheckIter
    CheckIter -->|是| Adjust[根据suggestions调整]
    CheckIter -->|否| ReturnBest[返回最佳结果]
    Adjust --> Loop
    Success --> ReturnResult[返回当前结果]
    ReturnBest --> End[结束]
    ReturnResult --> End
    Loop -->|否| ReturnBest
```

### 迭代参数

- **最大迭代次数**: 3次
- **评分阈值**: 80分
- **停止条件**: 
  - 评分达到阈值（≥80分）
  - 达到最大迭代次数（3次）

### 迭代逻辑详解

#### 1. AnalyzerAgent迭代（块拆分）

**位置**: `src/log_parser_agent/core/agents/analyzer_agent/analyzer.py` 的 `split_into_blocks` 方法

**迭代过程**:
```python
for iteration in range(max_iterations):  # 最多3次
    # 1. 执行块拆分
    blocks_result = self._perform_block_splitting(file_path, all_lines, section_map)
    
    # 2. 调用Critic评估
    evaluation = self.critic.evaluate(blocks_result, file_path=file_path)
    score = evaluation.get("score", 0)
    suggestions = evaluation.get("suggestions", [])
    
    # 3. 记录最佳结果
    if score > best_score:
        best_score = score
        best_result = blocks_result
    
    # 4. 如果达到阈值，停止迭代
    if score >= threshold_score:  # 80分
        # 生成split_block函数并返回
        return final_result
    
    # 5. 否则根据suggestions调整（TODO: 实现调整逻辑）
    # 目前占位实现，不实际调整
```

**如何根据suggestions调整**:
- 协作者需要在`_perform_block_splitting`方法中实现调整逻辑
- 可以根据suggestions修改section识别规则、格式检测规则等
- 例如：如果suggestions包含"块边界不合理"，可以调整块边界识别逻辑

#### 2. TabularAgent/KVAgent/DescriptionAgent迭代（代码生成）

**位置**: 各Agent的`_generate_block_based_code`方法

**迭代过程**:
```python
for iteration in range(max_iterations):  # 最多3次
    # 1. 生成代码
    generated_code = self._llm_optimize_xxx_code(blocks, block_type)
    
    # 2. 调用Critic评估
    evaluation = self.critic.evaluate(
        {"code": generated_code}, 
        blocks=blocks, 
        block_type=block_type
    )
    score = evaluation.get("score", 0)
    suggestions = evaluation.get("suggestions", [])
    
    # 3. 记录最佳结果
    if score > best_score:
        best_score = score
        best_code = generated_code
    
    # 4. 如果达到阈值，停止迭代
    if score >= threshold_score:  # 80分
        return best_code
    
    # 5. 否则根据suggestions调整prompt后重新生成
    # 将suggestions添加到prompt中，指导LLM改进代码
    # 例如：在system_prompt中添加"根据以下建议改进代码：{suggestions}"
```

**如何根据suggestions调整**:
- 将suggestions集成到LLM的system_prompt中
- 在prompt中明确说明需要改进的问题
- 例如：如果suggestions包含"表头识别不准确"，可以在prompt中强调表头识别的重要性

### 迭代反馈机制

#### Critic返回的suggestions格式

```python
{
    "score": 75,  # 当前评分
    "suggestions": [
        "块边界不合理：块1的end_line小于start_line",
        "表头识别不准确：将数字行误识别为表头",
        "代码语法错误：缺少冒号",
        # ...
    ],
    "details": {
        "block_type_distribution": {...},
        "syntax_valid": True,
        # ...
    }
}
```

#### Agent如何使用suggestions

1. **AnalyzerAgent**: 
   - 根据suggestions调整块拆分逻辑
   - 修改section识别规则
   - 调整格式检测阈值

2. **TabularAgent/KVAgent/DescriptionAgent**:
   - 将suggestions添加到LLM prompt中
   - 在prompt中明确说明需要改进的问题
   - 提供具体的改进方向

### 迭代效果验证

每次迭代后，Critic会重新评估，如果评分提高，说明调整有效。如果评分没有提高或下降，Agent会：
- 保留最佳结果
- 尝试不同的调整策略
- 如果达到最大迭代次数，返回最佳结果

---

## 实现示例

### 示例1: AnalyzerCritic实现（包含数据读取）

```python
"""
Analyzer Agent 评判器：评估块拆分结果的质量
"""
from typing import Dict, Any, List
import json
from pathlib import Path


class AnalyzerCritic:
    """Analyzer Agent 评判器"""
    
    def __init__(self):
        """初始化评判器"""
        # 可以在这里初始化评估模型、规则等
        pass
    
    def evaluate(self, result: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """
        评估块拆分结果的质量
        
        Args:
            result: 块拆分结果，包含blocks列表
            **kwargs: 其他参数，可能包含：
                - file_path: str - 原始文件路径
                - log_dir: str - 日志目录路径（如果传递）
                - tmp_dir: str - 临时代码目录路径（如果传递）
        
        Returns:
            {
                "score": int,  # 0-100的评分
                "suggestions": List[str],  # 改进建议列表
                "details": Dict[str, Any]  # 详细信息
            }
        """
        blocks = result.get("blocks", [])
        file_path = kwargs.get("file_path", "")
        log_dir = kwargs.get("log_dir", "")
        tmp_dir = kwargs.get("tmp_dir", "")
        
        # 读取blocks.json获取完整数据（如果log_dir可用）
        if log_dir:
            blocks_json_path = Path(log_dir) / "blocks.json"
            if blocks_json_path.exists():
                with open(blocks_json_path, "r", encoding="utf-8") as f:
                    blocks_data = json.load(f)
                    # 可以使用blocks_data获取更完整的信息
        
        # 读取split_block_script.py验证生成的代码（如果tmp_dir可用）
        if tmp_dir:
            split_block_script_path = Path(tmp_dir) / "split_block_script.py"
            if split_block_script_path.exists():
                with open(split_block_script_path, "r", encoding="utf-8") as f:
                    split_block_code = f.read()
                    # 可以验证生成的代码质量
        
        # TODO: 实现评估逻辑
        # 1. 读取原始文件（如果需要）
        # 2. 分析块拆分结果的质量
        # 3. 计算评分
        # 4. 生成改进建议
        
        score = 80  # 示例评分
        suggestions = []  # 示例建议列表
        details = {}  # 详细信息
        
        # 示例：检查块类型分布
        block_types = {}
        for block in blocks:
            block_type = block.get("blockType", "Unknown")
            block_types[block_type] = block_types.get(block_type, 0) + 1
        
        details["block_type_distribution"] = block_types
        
        # 示例：检查块边界合理性
        for i, block in enumerate(blocks):
            start_line = block.get("start_line", 0)
            end_line = block.get("end_line", 0)
            if end_line < start_line:
                suggestions.append(f"块 {i+1} 的边界不合理：end_line ({end_line}) < start_line ({start_line})")
                score -= 10
        
        return {
            "score": max(0, min(100, score)),  # 确保评分在0-100范围内
            "suggestions": suggestions,
            "details": details
        }
```

### 示例2: TabularCritic实现（包含数据读取）

```python
"""
Tabular Agent 评判器：评估表格代码生成的质量
"""
from typing import Dict, Any, List
import ast
import json
from pathlib import Path


class TabularCritic:
    """Tabular Agent 评判器"""
    
    def __init__(self):
        """初始化评判器"""
        pass
    
    def evaluate(self, result: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """
        评估表格代码生成的质量
        
        Args:
            result: 生成的代码字符串或相关结果，格式为 {"code": str}
            **kwargs: 其他参数，可能包含：
                - blocks: List[Dict] - 相关的Table块列表
                - block_type: str - 块类型（"Table"）
                - file_path: str - 原始文件路径
                - log_dir: str - 日志目录路径（如果传递）
                - tmp_dir: str - 临时代码目录路径（如果传递）
        
        Returns:
            {
                "score": int,  # 0-100的评分
                "suggestions": List[str],  # 改进建议列表
                "details": Dict[str, Any]  # 详细信息
            }
        """
        # 优先从result获取代码，如果没有则从tmp_dir读取
        code = result.get("code", "")
        blocks = kwargs.get("blocks", [])
        log_dir = kwargs.get("log_dir", "")
        tmp_dir = kwargs.get("tmp_dir", "")
        
        # 如果代码为空，尝试从tmp_dir读取完整代码
        if not code and tmp_dir:
            script_path = Path(tmp_dir) / "table_script.py"
            if script_path.exists():
                with open(script_path, "r", encoding="utf-8") as f:
                    code = f.read()
        
        # 读取Agent的输入输出JSON获取上下文
        if log_dir:
            log_dir_path = Path(log_dir)
            # 读取输入JSON
            input_json_path = log_dir_path / "table_agent_input.json"
            if input_json_path.exists():
                with open(input_json_path, "r", encoding="utf-8") as f:
                    agent_input = json.load(f)
                    # 可以使用agent_input获取块的详细信息
            
            # 读取输出JSON
            output_json_path = log_dir_path / "table_agent_output.json"
            if output_json_path.exists():
                with open(output_json_path, "r", encoding="utf-8") as f:
                    agent_output = json.load(f)
                    # 可以使用agent_output获取代码预览等信息
        
        score = 80
        suggestions = []
        details = {}
        
        # 示例：检查代码语法
        try:
            ast.parse(code)
            details["syntax_valid"] = True
        except SyntaxError as e:
            details["syntax_valid"] = False
            suggestions.append(f"代码语法错误: {str(e)}")
            score -= 30
        
        # 示例：检查是否包含process_table_block函数
        if "def process_table_block" not in code:
            suggestions.append("代码中缺少process_table_block函数定义")
            score -= 20
        
        # 示例：检查输出JSON格式
        if "blockType" not in code or '"Table"' not in code:
            suggestions.append("代码可能未正确输出Table格式的JSON")
            score -= 10
        
        # 示例：检查表头识别逻辑
        if "headers" not in code or "表头" not in code:
            suggestions.append("代码中可能缺少表头识别逻辑")
            score -= 10
        
        return {
            "score": max(0, min(100, score)),
            "suggestions": suggestions,
            "details": details
        }
```

---

## 评分标准建议

### 评分范围

- **90-100分**: 优秀，质量很高，可以直接使用
- **80-89分**: 良好，质量较好，有少量改进空间
- **70-79分**: 中等，质量一般，需要改进
- **60-69分**: 及格，质量较差，需要较大改进
- **0-59分**: 不及格，质量很差，需要大量改进

### 评估维度建议

#### AnalyzerCritic评估维度：
1. **块类型识别准确性**（30分）
2. **块边界合理性**（25分）
3. **块完整性**（25分）
4. **块内容质量**（20分）

#### TabularCritic/KVCritic/DescriptionCritic评估维度：
1. **代码语法正确性**（30分）
2. **功能正确性**（30分）
3. **输出格式正确性**（20分）
4. **代码质量**（20分）

#### CriticAgent评估维度：
1. **代码正确性**（30分）
2. **代码结构**（20分）
3. **错误处理**（15分）
4. **代码可读性**（15分）
5. **功能完整性**（20分）

---

## 集成说明

### 工作流已集成

评判器已经集成到工作流中，协作者**无需修改工作流代码**。只需要：

1. 在对应的`critic.py`文件中实现`evaluate`方法
2. 确保返回格式符合接口定义
3. 工作流会自动调用评判器进行迭代优化

### 迭代优化机制

- **最大迭代次数**: 3次
- **评分阈值**: 80分
- **停止条件**: 评分达到阈值或达到最大迭代次数

### 建议使用方式

评判器可以：
- 读取Agent的输入输出JSON文件获取完整上下文
- 读取原始文件进行对比验证
- 执行生成的代码进行功能验证
- 使用LLM或其他评估模型进行质量评估
- 基于规则进行静态分析

---

## 注意事项

1. **接口兼容性**: 必须严格按照接口定义实现，确保返回格式一致
2. **性能考虑**: 评判器会在迭代循环中多次调用，注意性能优化
3. **错误处理**: 评判器应该能够优雅处理各种异常情况
4. **日志记录**: 建议在评判器中添加日志记录，便于调试
5. **可扩展性**: 评判器设计应该便于后续扩展和优化

---

## 联系方式

如有问题或需要帮助，请联系项目维护者。

