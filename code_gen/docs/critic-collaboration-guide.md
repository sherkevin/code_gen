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
- Agent的输入输出JSON保存在 `log/run_{timestamp}_{filename}/` 目录下：
  - `split_blocks_input.json` - 块拆分节点的输入
  - `split_blocks_output.json` - 块拆分节点的输出（包含blocks结果）
  - `blocks.json` - 完整的块拆分结果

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
- `blocks` - 相关的Table块列表
- Agent的输入输出JSON保存在 `log/run_{timestamp}_{filename}/` 目录下：
  - `table_agent_input.json` - TabularAgent的输入
  - `table_agent_output.json` - TabularAgent的输出（包含生成的代码预览）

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
- `blocks` - 相关的KeyValues块列表
- Agent的输入输出JSON保存在 `log/run_{timestamp}_{filename}/` 目录下：
  - `kv_agent_input.json` - KVAgent的输入
  - `kv_agent_output.json` - KVAgent的输出（包含生成的代码预览）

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
- `blocks` - 相关的DescriptiveText块列表
- Agent的输入输出JSON保存在 `log/run_{timestamp}_{filename}/` 目录下：
  - `descriptivetext_agent_input.json` - DescriptionAgent的输入
  - `descriptivetext_agent_output.json` - DescriptionAgent的输出（包含生成的代码预览）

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

## 日志文件位置

所有Agent的输入输出JSON文件都保存在每次运行创建的日志目录中：

**日志目录格式**: `log/run_{timestamp}_{filename}/`

**包含的文件**:
- `analyze_input.json` / `analyze_output.json` - AnalyzerAgent的输入输出
- `split_blocks_input.json` / `split_blocks_output.json` - 块拆分节点的输入输出
- `blocks.json` - 完整的块拆分结果
- `table_agent_input.json` / `table_agent_output.json` - TabularAgent的输入输出
- `kv_agent_input.json` / `kv_agent_output.json` - KVAgent的输入输出
- `descriptivetext_agent_input.json` / `descriptivetext_agent_output.json` - DescriptionAgent的输入输出
- `merge_output.json` - 脚本合并节点的输出
- `validate_output.json` - 验证节点的输出
- `conversations.json` - 所有Agent与LLM的对话记录

**评判器可以读取这些JSON文件来获取完整的上下文信息**。

---

## 实现示例

### 示例1: AnalyzerCritic实现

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
            **kwargs: 其他参数（如file_path等）
        
        Returns:
            {
                "score": int,  # 0-100的评分
                "suggestions": List[str],  # 改进建议列表
                "details": Dict[str, Any]  # 详细信息
            }
        """
        blocks = result.get("blocks", [])
        file_path = kwargs.get("file_path", "")
        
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

### 示例2: TabularCritic实现

```python
"""
Tabular Agent 评判器：评估表格代码生成的质量
"""
from typing import Dict, Any, List
import ast


class TabularCritic:
    """Tabular Agent 评判器"""
    
    def __init__(self):
        """初始化评判器"""
        pass
    
    def evaluate(self, result: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """
        评估表格代码生成的质量
        
        Args:
            result: 生成的代码字符串或相关结果
            **kwargs: 其他参数（如blocks、file_path等）
        
        Returns:
            {
                "score": int,  # 0-100的评分
                "suggestions": List[str],  # 改进建议列表
                "details": Dict[str, Any]  # 详细信息
            }
        """
        code = result.get("code", "")
        blocks = kwargs.get("blocks", [])
        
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

