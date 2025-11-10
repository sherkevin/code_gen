# 日志解析代码生成器 Agent 系统 - 详细设计文档

## 1. 项目概述

### 1.1 项目简介

日志解析代码生成器 Agent 系统是一个基于 LangGraph 的多 Agent 协同系统，用于分析非结构化日志文件（.rpt、.text 等），并自动生成专门用于将该类文件转换为结构化 JSON 的 Python 代码。

### 1.2 核心功能

- **智能分析**：自动分析日志文件结构、检测数据模式（键值对、表格、层次结构）
- **代码生成**：基于分析结果自动生成生产就绪的 Python 转换脚本
- **代码验证**：自动验证生成代码的语法和逻辑正确性
- **记忆系统**：记录成功模式，提高后续生成代码的质量
- **版本管理**：自动管理生成的转换器代码版本

### 1.3 技术栈

- **框架**：LangGraph（多 Agent 状态机编排）
- **LLM**：chrisapi 提供商，gpt-5 模型
- **语言**：Python 3.8+
- **依赖**：LangChain, LangGraph, OpenAI API

---

## 2. 系统架构

### 2.1 整体架构

```
┌─────────────────────────────────────────────────────────────┐
│                      命令行接口 (CLI)                        │
│                    log_parser_agent.cli                      │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    LangGraph 工作流引擎                      │
│                    workflow.py                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Analyze │→ │ Generate │→ │ Validate │→ │ Finalize │   │
│  │  Node    │  │  Node    │  │  Node    │  │  Node    │   │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └──────────┘   │
│       │             │             │                         │
│       │             │             └─────┐                   │
│       │             │                   │                   │
│       └─────────────┴───────────────────┘                   │
│                     (条件路由)                                │
└──────────────────────────┬──────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
┌───────────────┐  ┌───────────────┐  ┌───────────────┐
│ AnalyzerAgent │  │ GeneratorAgent│  │ ValidatorAgent│
└───────┬───────┘  └───────┬───────┘  └───────┬───────┘
        │                  │                  │
        └──────────────────┼──────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
┌───────────────┐  ┌───────────────┐  ┌───────────────┐
│  Tools Module │  │  LLM Client   │  │ Memory System │
│               │  │               │  │               │
│ - File        │  │ - chrisapi    │  │ - Conversation│
│   Analyzer    │  │ - gpt-5       │  │ - Patterns    │
│ - Pattern     │  │               │  │               │
│   Detector    │  │               │  │               │
│ - Code        │  │               │  │               │
│   Generator   │  │               │  │               │
│ - Code        │  │               │  │               │
│   Validator   │  │               │  │               │
└───────────────┘  └───────────────┘  └───────────────┘
```

### 2.2 模块划分

```
log_parser_agent/
├── cli.py                    # 命令行入口
├── main.py                   # 模块入口
├── workflow.py               # LangGraph 工作流定义
└── core/
    ├── llm_client.py         # LLM 客户端封装
    ├── agents/               # Agent 实现
    │   ├── analyzer_agent.py
    │   ├── generator_agent.py
    │   └── validator_agent.py
    ├── tools/                # 工具模块
    │   ├── file_analyzer.py
    │   ├── pattern_detector.py
    │   ├── code_generator.py
    │   └── code_validator.py
    └── memory/               # 记忆系统
        └── conversation_memory.py
```

---

## 3. 功能设计

### 3.1 核心工作流程

系统采用状态机模式，通过 LangGraph 编排以下工作流：

1. **分析阶段 (Analyze)**
   - 读取输入日志文件
   - 分析文件结构（行数、编码、分隔符等）
   - 检测数据模式（键值对、表格、层次结构）
   - 提取关键信息（数据类型、节段等）
   - 使用 LLM 进行深度分析

2. **代码生成阶段 (Generate)**
   - 基于分析结果生成基础代码模板
   - 使用 LLM 优化代码，添加错误处理、日志等
   - 参考记忆系统中的成功模式
   - 生成完整的 Python 转换脚本

3. **验证阶段 (Validate)**
   - 语法验证（Python AST 解析）
   - 结构检查（关键组件验证）
   - 代码质量检查
   - 使用 LLM 进行逻辑审查

4. **最终化阶段 (Finalize)**
   - 保存生成的代码到指定路径
   - 自动版本管理（如文件已存在，添加版本号）
   - 保存成功模式到记忆系统

### 3.2 数据模式检测

系统支持检测以下数据模式：

- **键值对模式 (key_value)**
  - 格式：`key: value` 或 `key=value`
  - 支持一行中包含多个键值对
  - 检测阈值：30% 的行包含键值对特征

- **表格模式 (tabular)**
  - 格式：使用分隔符（制表符、逗号、管道符等）分隔的列
  - 检测条件：至少 50% 的行具有相同的列数
  - 支持自动识别表头

- **层次结构模式 (hierarchical)**
  - 格式：通过缩进或嵌套表示层次关系
  - 检测条件：至少 30% 的行包含不同级别的缩进

- **混合模式 (mixed)**
  - 包含多种模式的组合

- **未知模式 (unknown)**
  - 无法识别的格式，使用通用解析器

### 3.3 代码生成特性

生成的 Python 代码包含以下特性：

- ✅ 完整的命令行参数解析（argparse）
- ✅ 全面的错误处理和异常捕获
- ✅ 日志记录功能（logging 模块）
- ✅ 正确处理检测到的特定日志格式
- ✅ 最小化信息损失
- ✅ 结构合理的 JSON 输出
- ✅ 详细的代码注释和文档字符串
- ✅ 支持大文件处理（逐行读取）

### 3.4 版本管理

系统自动管理生成的转换器代码版本：

- 如果目标路径已存在同名转换器，自动添加版本号（`_v0`, `_v1`, `_v2`...）
- 保留所有历史版本，方便对比和改进
- 版本号从 0 开始递增

---

## 4. 函数设计

### 4.1 命令行接口 (CLI)

#### `main()`
**位置**：`cli.py`

**功能**：命令行入口主函数

**参数**：通过 argparse 解析
- `input`: 输入日志文件路径（必需）
- `-o, --output`: 输出的 Python 代码文件路径（可选）
- `--config`: LLM 配置文件路径（可选，默认：`config/llm_config.toml`）
- `--memory-file`: 记忆存储文件路径（可选）
- `-v, --verbose`: 启用详细输出

**流程**：
1. 解析命令行参数
2. 验证输入文件存在
3. 确定输出路径（自动或指定）
4. 初始化 LLM 客户端
5. 初始化记忆系统（如果指定）
6. 创建 Agents
7. 创建工作流
8. 执行工作流
9. 保存记忆并输出结果

#### `determine_converter_path(input_file: str, base_dir: str = "converters") -> str`
**位置**：`cli.py`

**功能**：根据输入文件确定转换器的存储路径

**参数**：
- `input_file`: 输入文件路径
- `base_dir`: 基础目录（默认：`"converters"`）

**返回**：转换器文件路径（如果文件已存在则包含版本号）

**规则**：
- 路径格式：`converters/by_name/{filename}/{filename}_converter.py`
- 如果文件已存在，自动添加版本号

#### `find_next_version_path(base_path: str) -> str`
**位置**：`cli.py`

**功能**：找到下一个可用的版本号路径

**参数**：
- `base_path`: 基础文件路径（不含版本号）

**返回**：可用的文件路径（如果基础路径存在则包含版本号）

**逻辑**：
- 从 `_v0` 开始查找，直到找到不存在的版本号
- 如果基础路径不存在，直接返回基础路径

---

### 4.2 工作流定义 (Workflow)

#### `create_workflow(analyzer, generator, validator) -> StateGraph`
**位置**：`workflow.py`

**功能**：创建 LangGraph 工作流

**参数**：
- `analyzer`: AnalyzerAgent 实例
- `generator`: GeneratorAgent 实例
- `validator`: ValidatorAgent 实例

**返回**：编译后的 StateGraph 实例

**工作流结构**：
```
Entry → analyze → generate → validate → [regenerate | finalize] → END
                                              ↑            |
                                              └────────────┘
```

#### `AgentState` (TypedDict)
**位置**：`workflow.py`

**功能**：定义 Agent 状态数据结构

**字段**：
- `file_path: str`: 输入文件路径
- `output_path: str`: 输出文件路径
- `analysis_result: dict`: 分析结果
- `generated_code: str`: 生成的代码
- `validation_result: dict`: 验证结果
- `messages: list[BaseMessage]`: 消息列表（用于 LangGraph）
- `next_step: Literal["analyze", "generate", "validate", "finalize"]`: 下一步操作
- `regenerate_count: int`: 重新生成次数

#### `analyze_node(analyzer: AnalyzerAgent)`
**位置**：`workflow.py`

**功能**：分析节点函数

**流程**：
1. 调用 AnalyzerAgent.analyze() 分析文件
2. 更新状态中的 analysis_result
3. 添加消息到 messages
4. 设置 next_step 为 "generate"

#### `generate_node(generator: GeneratorAgent)`
**位置**：`workflow.py`

**功能**：代码生成节点函数

**流程**：
1. 调用 GeneratorAgent.generate() 生成代码
2. 更新状态中的 generated_code
3. 添加消息到 messages
4. 设置 next_step 为 "validate"

#### `validate_node(validator: ValidatorAgent)`
**位置**：`workflow.py`

**功能**：验证节点函数

**流程**：
1. 调用 ValidatorAgent.validate() 验证代码
2. 更新状态中的 validation_result
3. 添加消息到 messages
4. 根据验证结果设置 next_step（"finalize" 或 "generate"）

#### `finalize_node(state: AgentState) -> AgentState`
**位置**：`workflow.py`

**功能**：最终化节点函数

**流程**：
1. 创建输出目录（如果不存在）
2. 保存生成的代码到文件
3. 添加消息到 messages
4. 设置 next_step 为 "finalize"

#### `should_regenerate(state: AgentState) -> Literal["regenerate", "finalize"]`
**位置**：`workflow.py`

**功能**：判断是否需要重新生成代码

**逻辑**：
- 如果验证通过，返回 "finalize"
- 如果有严重错误且重新生成次数 < 2，返回 "regenerate"
- 否则返回 "finalize"

---

### 4.3 LLM 客户端

#### `create_llm(config_path: Optional[str] = None) -> BaseChatModel`
**位置**：`core/llm_client.py`

**功能**：创建 LangChain 兼容的 LLM 客户端

**参数**：
- `config_path`: 配置文件路径（可选，默认使用项目配置）

**返回**：LangChain ChatModel 实例

**配置项**：
- `model_provider`: "chrisapi"
- `model`: "gpt-5"
- `base_url`: chrisapi API 地址
- `API_KEY`: API 密钥

#### `load_llm_config(config_path: Optional[str] = None) -> Dict[str, Any]`
**位置**：`core/llm_client.py`

**功能**：加载 LLM 配置文件

**参数**：
- `config_path`: 配置文件路径（可选）

**返回**：配置字典

**配置格式**：TOML 格式

---

### 4.4 分析 Agent

#### `AnalyzerAgent`
**位置**：`core/agents/analyzer_agent.py`

**类方法**：

##### `__init__(self, llm: BaseChatModel)`
初始化分析 Agent

**参数**：
- `llm`: 语言模型实例

##### `analyze(self, file_path: str) -> Dict[str, Any]`
分析日志文件

**参数**：
- `file_path`: 文件路径

**返回**：分析结果字典，包含：
- `file_analysis`: 文件结构分析结果
- `pattern_info`: 模式检测结果
- `llm_analysis`: LLM 深度分析结果
- `summary`: 分析摘要文本

**流程**：
1. 使用工具进行基础分析（文件结构、模式检测）
2. 根据模式类型提取详细信息
3. 使用 LLM 进行高级分析
4. 生成分析摘要

##### `_llm_analyze(self, file_analysis: Dict[str, Any], pattern_info: Dict[str, Any]) -> Dict[str, Any]`
使用 LLM 进行高级分析

**返回**：LLM 分析结果，包含：
- `analysis`: 分析文本
- `success`: 是否成功

---

### 4.5 代码生成 Agent

#### `GeneratorAgent`
**位置**：`core/agents/generator_agent.py`

**类方法**：

##### `__init__(self, llm: BaseChatModel, memory: ConversationMemory = None)`
初始化代码生成 Agent

**参数**：
- `llm`: 语言模型实例
- `memory`: 记忆系统实例（可选）

##### `generate(self, analysis_result: Dict[str, Any]) -> str`
生成 Python 代码

**参数**：
- `analysis_result`: 分析结果（来自 AnalyzerAgent）

**返回**：Python 代码字符串

**流程**：
1. 使用工具生成基础代码模板
2. 使用 LLM 优化代码
3. 参考记忆系统中的相似成功模式
4. 保存成功模式到记忆系统

##### `_llm_optimize_code(self, base_code: str, analysis_result: Dict[str, Any]) -> str`
使用 LLM 优化生成的代码

**返回**：优化后的 Python 代码

**优化要求**：
- 包含完整的命令行参数解析
- 包含错误处理和异常捕获
- 包含日志记录功能
- 正确处理检测到的日志格式
- 最小化信息损失
- 生成结构合理的 JSON 输出
- 包含详细的代码注释

---

### 4.6 验证 Agent

#### `ValidatorAgent`
**位置**：`core/agents/validator_agent.py`

**类方法**：

##### `__init__(self, llm: BaseChatModel)`
初始化验证 Agent

**参数**：
- `llm`: 语言模型实例

##### `validate(self, code: str) -> Dict[str, Any]`
验证代码

**参数**：
- `code`: Python 代码字符串

**返回**：验证结果字典，包含：
- `valid`: 是否通过结构验证
- `syntax_valid`: 是否通过语法验证
- `structure_check`: 结构检查结果
- `llm_review`: LLM 审查结果
- `overall_valid`: 整体是否有效
- `errors`: 错误列表
- `warnings`: 警告列表

**流程**：
1. 使用工具进行基础验证（语法、结构）
2. 使用 LLM 进行逻辑审查
3. 综合判断代码是否有效

##### `_llm_review_code(self, code: str, validation_report: Dict[str, Any]) -> Dict[str, Any]`
使用 LLM 审查代码逻辑

**返回**：LLM 审查结果

---

### 4.7 工具模块

#### 文件分析工具 (`file_analyzer.py`)

##### `analyze_file_structure(file_path: str, sample_lines: int = 100) -> Dict[str, Any]`
分析日志文件结构

**参数**：
- `file_path`: 文件路径
- `sample_lines`: 采样行数（默认：100）

**返回**：分析结果字典，包含：
- `file_path`: 文件路径
- `total_lines`: 总行数
- `sample_lines`: 采样行列表
- `delimiters`: 检测到的分隔符
- `patterns`: 检测到的模式
- `data_types`: 检测到的数据类型

##### `generate_analysis_summary(analysis: Dict[str, Any]) -> str`
生成分析摘要文本

#### 模式检测工具 (`pattern_detector.py`)

##### `detect_pattern_type(lines: List[str]) -> str`
检测主要的模式类型

**返回**：模式类型字符串（`"key_value"`, `"tabular"`, `"hierarchical"`, `"mixed"`, `"unknown"`）

##### `extract_key_value_pairs(lines: List[str]) -> List[Dict[str, str]]`
提取键值对

**返回**：键值对列表，每个元素包含 `key` 和 `value`

##### `extract_tabular_structure(lines: List[str]) -> Optional[Dict[str, Any]]`
提取表格结构

**返回**：表格结构字典，包含：
- `delimiter`: 分隔符
- `header`: 表头列表
- `sample_rows`: 样本行列表

##### `extract_hierarchical_structure(lines: List[str]) -> List[Dict[str, Any]]`
提取层次结构

**返回**：层次结构列表，每个元素包含：
- `level`: 层级
- `content`: 内容
- `line`: 行号
- `parent`: 父节点内容（如果有）

##### `analyze_sections(lines: List[str]) -> List[Dict[str, Any]]`
分析节段

**返回**：节段列表

#### 代码生成工具 (`code_generator.py`)

##### `generate_code_template(analysis: Dict[str, Any], pattern_info: Dict[str, Any]) -> str`
生成 Python 代码模板

**参数**：
- `analysis`: 文件分析结果
- `pattern_info`: 模式检测结果

**返回**：Python 代码字符串

**模板类型**：
- 键值对解析器模板
- 表格解析器模板
- 层次结构解析器模板
- 通用解析器模板

##### `_generate_key_value_parser(analysis, pattern_info) -> str`
生成键值对解析器代码

##### `_generate_tabular_parser(analysis, pattern_info) -> str`
生成表格解析器代码

##### `_generate_hierarchical_parser(analysis, pattern_info) -> str`
生成层次结构解析器代码

##### `_generate_generic_parser(analysis, pattern_info) -> str`
生成通用解析器代码

#### 代码验证工具 (`code_validator.py`)

##### `validate_generated_code(code: str) -> Dict[str, Any]`
完整验证生成的代码

**返回**：验证报告字典，包含：
- `valid`: 是否通过结构验证
- `syntax_valid`: 是否通过语法验证
- `structure_check`: 结构检查结果
- `quality_suggestions`: 质量建议列表
- `errors`: 错误列表
- `warnings`: 警告列表

##### `validate_python_syntax(code: str) -> Tuple[bool, Optional[str], Optional[List[str]]]`
验证 Python 代码语法

**返回**：`(是否有效, 错误信息, 警告列表)`

##### `validate_code_structure(code: str) -> Dict[str, Any]`
验证代码结构（检查关键组件）

**检查项**：
- 是否有 `__main__` 块
- 是否导入 `argparse`
- 是否导入 `logging`
- 是否导入 `json`
- 是否有错误处理（try-except）
- 是否有文件操作

##### `check_code_quality(code: str) -> List[str]`
检查代码质量

**检查项**：
- 是否有文档字符串
- 代码长度是否合理
- 是否有足够的注释

---

### 4.8 记忆系统

#### `ConversationMemory`
**位置**：`core/memory/conversation_memory.py`

**类方法**：

##### `__init__(self, storage_path: Optional[str] = None)`
初始化记忆系统

**参数**：
- `storage_path`: 持久化存储路径（JSON 文件，可选）

**数据结构**：
```python
{
    "conversations": [],           # 对话历史
    "successful_patterns": [],     # 成功模式
    "file_formats": {},            # 文件格式信息
}
```

##### `add_conversation(self, role: str, content: str, metadata: Optional[Dict[str, Any]] = None)`
添加对话记录

**参数**：
- `role`: 角色（`"user"`, `"assistant"`, `"system"`）
- `content`: 内容
- `metadata`: 元数据（可选）

##### `add_successful_pattern(self, pattern_type: str, file_format: str, code_snippet: str)`
添加成功的解析模式

**参数**：
- `pattern_type`: 模式类型
- `file_format`: 文件格式描述
- `code_snippet`: 成功的代码片段

##### `get_similar_patterns(self, pattern_type: str, limit: int = 5) -> List[Dict[str, Any]]`
获取相似的成功模式

**参数**：
- `pattern_type`: 模式类型
- `limit`: 返回数量限制

**返回**：相似模式列表

##### `save(self)`
保存记忆到文件

##### `load(self)`
从文件加载记忆

##### `clear(self)`
清空记忆

---

## 5. 多 Agent 协同设计

### 5.1 Agent 角色划分

系统采用三种专门的 Agent，每个 Agent 负责不同的任务：

#### 5.1.1 AnalyzerAgent（分析 Agent）

**职责**：
- 分析日志文件的结构和格式
- 检测数据模式（键值对、表格、层次结构等）
- 提取关键信息（分隔符、数据类型、节段等）
- 使用 LLM 进行深度分析，提供解析策略建议

**输入**：
- 日志文件路径

**输出**：
- 文件分析结果（结构、分隔符、数据类型等）
- 模式检测结果（模式类型、详细信息）
- LLM 分析结果（深度分析、策略建议）
- 分析摘要文本

**工具依赖**：
- `analyze_file_structure()`: 分析文件结构
- `detect_pattern_type()`: 检测模式类型
- `extract_key_value_pairs()`: 提取键值对
- `extract_tabular_structure()`: 提取表格结构
- `extract_hierarchical_structure()`: 提取层次结构
- `analyze_sections()`: 分析节段

#### 5.1.2 GeneratorAgent（代码生成 Agent）

**职责**：
- 基于分析结果生成 Python 代码模板
- 使用 LLM 优化代码，添加错误处理、日志等
- 参考记忆系统中的成功模式
- 保存成功模式到记忆系统

**输入**：
- AnalyzerAgent 的分析结果

**输出**：
- 完整的 Python 转换脚本

**工具依赖**：
- `generate_code_template()`: 生成代码模板
- 记忆系统：获取相似成功模式

**LLM 使用**：
- 优化代码，确保代码完整、健壮、符合最佳实践

#### 5.1.3 ValidatorAgent（验证 Agent）

**职责**：
- 验证生成代码的 Python 语法
- 检查代码结构（关键组件是否齐全）
- 检查代码质量（注释、文档字符串等）
- 使用 LLM 进行逻辑审查

**输入**：
- GeneratorAgent 生成的代码

**输出**：
- 验证结果（语法验证、结构检查、质量检查）
- LLM 审查结果（逻辑审查、改进建议）

**工具依赖**：
- `validate_generated_code()`: 完整验证代码
- `validate_python_syntax()`: 验证语法
- `validate_code_structure()`: 验证结构
- `check_code_quality()`: 检查质量

### 5.2 Agent 协同流程

```
┌─────────────────────────────────────────────────────────────┐
│                     工作流执行流程                            │
└─────────────────────────────────────────────────────────────┘

1. 初始化阶段
   ├─ 创建 LLM 客户端
   ├─ 初始化记忆系统（可选）
   └─ 创建三个 Agent 实例

2. 分析阶段 (AnalyzerAgent)
   ├─ 读取日志文件
   ├─ 使用工具分析文件结构
   ├─ 检测数据模式
   ├─ 提取关键信息
   └─ 使用 LLM 进行深度分析
   └─ 输出分析结果到状态

3. 代码生成阶段 (GeneratorAgent)
   ├─ 获取分析结果
   ├─ 使用工具生成基础代码模板
   ├─ 从记忆系统获取相似成功模式（可选）
   ├─ 使用 LLM 优化代码
   └─ 保存成功模式到记忆系统
   └─ 输出生成的代码到状态

4. 验证阶段 (ValidatorAgent)
   ├─ 获取生成的代码
   ├─ 使用工具验证语法和结构
   ├─ 使用 LLM 进行逻辑审查
   └─ 输出验证结果到状态

5. 条件路由
   ├─ 如果验证通过 → 进入最终化阶段
   └─ 如果验证失败且重新生成次数 < 2 → 返回代码生成阶段
   └─ 否则 → 进入最终化阶段（即使有警告）

6. 最终化阶段
   ├─ 保存生成的代码到文件
   ├─ 自动版本管理
   └─ 保存记忆系统（如果启用）
```

### 5.3 状态传递机制

系统使用 LangGraph 的 `AgentState` 类型在 Agent 之间传递状态：

```python
AgentState = {
    "file_path": str,              # AnalyzerAgent 使用
    "output_path": str,            # Finalize 使用
    "analysis_result": dict,       # AnalyzerAgent → GeneratorAgent
    "generated_code": str,         # GeneratorAgent → ValidatorAgent
    "validation_result": dict,     # ValidatorAgent → 条件路由
    "messages": list,              # LangGraph 消息历史
    "next_step": str,              # 下一步操作
    "regenerate_count": int,       # 重新生成计数
}
```

### 5.4 错误处理和重试机制

#### 5.4.1 重试策略

- **验证失败重试**：如果验证失败，最多重新生成 2 次
- **LLM 调用失败**：如果 LLM 调用失败，使用基础代码模板

#### 5.4.2 错误处理

- **文件读取错误**：在文件分析工具中捕获并返回错误信息
- **LLM 连接错误**：在 LLM 客户端中捕获并抛出异常
- **代码保存错误**：在最终化节点中捕获并记录错误

### 5.5 记忆系统集成

记忆系统在代码生成阶段发挥作用：

1. **读取相似模式**：
   - GeneratorAgent 在生成代码前，从记忆系统获取相似的成功模式
   - 将相似模式作为参考，传递给 LLM 优化代码

2. **保存成功模式**：
   - GeneratorAgent 在生成代码后，将成功模式保存到记忆系统
   - 包括模式类型、文件格式、代码片段

3. **记忆持久化**：
   - 记忆系统支持 JSON 文件持久化
   - 在工作流完成后自动保存

---

## 6. 外部执行命令

### 6.1 主要命令

#### 6.1.1 基本用法

```bash
# 使用脱敏后的文件生成转换器（自动确定输出路径）
python -m log_parser_agent.cli data/desensitized/test_mask.rpt

# 指定输出路径
python -m log_parser_agent.cli data/desensitized/test_mask.rpt -o converters/custom/converter.py

# 启用详细输出和记忆系统
python -m log_parser_agent.cli data/desensitized/test_mask.rpt -v --memory-file .memory/test_mask.json

# 指定配置文件
python -m log_parser_agent.cli data/desensitized/test_mask.rpt --config config/custom_llm_config.toml
```

#### 6.1.2 命令行工具（如果已安装）

```bash
# 基本用法
log-parser-agent data/desensitized/test_mask.rpt

# 指定输出路径
log-parser-agent data/desensitized/test_mask.rpt -o converters/custom/converter.py

# 启用详细输出
log-parser-agent data/desensitized/test_mask.rpt -v
```

### 6.2 命令参数说明

| 参数 | 类型 | 必需 | 说明 |
|------|------|------|------|
| `input` | 位置参数 | 是 | 输入日志文件路径（.rpt, .text 等） |
| `-o, --output` | 可选 | 否 | 输出的 Python 代码文件路径（默认：`converters/by_name/{filename}/{filename}_converter.py`） |
| `--config` | 可选 | 否 | LLM 配置文件路径（默认：`config/llm_config.toml`） |
| `--memory-file` | 可选 | 否 | 记忆存储文件路径（可选，启用记忆系统） |
| `-v, --verbose` | 标志 | 否 | 启用详细输出 |

### 6.3 数据脱敏工具

在生成转换器之前，需要先对原始日志文件进行脱敏处理：

```bash
# 脱敏单个文件
python scripts/desensitize.py data/input/test_mask.rpt data/desensitized/test_mask.rpt

# 批量处理
for file in data/input/*.rpt; do
    python scripts/desensitize.py "$file" "data/desensitized/$(basename $file)"
done

# 使用自定义映射文件
python scripts/desensitize.py data/input/test.rpt data/desensitized/test.rpt --map-file mappings/test.json --persist-map
```

### 6.4 使用生成的转换器

生成的转换器可以在内网环境中使用，处理原始文件：

```bash
# 在内网环境：使用生成的转换器处理原始文件
python converters/by_name/test_mask/test_mask_converter.py data/input/test_mask.rpt output/json/test_mask.json

# 如果生成了多个版本，使用最新版本
python converters/by_name/test_mask/test_mask_converter_v1.py data/input/test_mask.rpt output/json/test_mask.json
```

### 6.5 测试 LLM 连接

```bash
python -c "from log_parser_agent.core.llm_client import test_llm_connection; test_llm_connection()"
```

---

## 7. 数据流和状态管理

### 7.1 数据流图

```
输入文件 (data/desensitized/*.rpt)
    │
    ▼
[AnalyzerAgent]
    │
    ├─→ 文件分析工具 ──→ 文件结构信息
    ├─→ 模式检测工具 ──→ 模式类型和详细信息
    └─→ LLM 深度分析 ──→ 解析策略建议
    │
    ▼
分析结果 (analysis_result)
    │
    ▼
[GeneratorAgent]
    │
    ├─→ 代码生成工具 ──→ 基础代码模板
    ├─→ 记忆系统 ──→ 相似成功模式（可选）
    └─→ LLM 优化 ──→ 完整 Python 代码
    │
    ▼
生成的代码 (generated_code)
    │
    ▼
[ValidatorAgent]
    │
    ├─→ 语法验证工具 ──→ 语法检查结果
    ├─→ 结构检查工具 ──→ 结构检查结果
    └─→ LLM 逻辑审查 ──→ 逻辑审查结果
    │
    ▼
验证结果 (validation_result)
    │
    ├─→ 验证通过 ──→ [Finalize] ──→ 保存代码文件
    └─→ 验证失败 ──→ [重新生成] (最多2次)
```

### 7.2 状态转换

```
初始状态
    │
    ├─ file_path: "data/desensitized/test.rpt"
    ├─ output_path: "converters/by_name/test/test_converter.py"
    ├─ analysis_result: {}
    ├─ generated_code: ""
    ├─ validation_result: {}
    ├─ messages: []
    ├─ next_step: "analyze"
    └─ regenerate_count: 0
    │
    ▼
[Analyze Node]
    │
    ├─ analysis_result: {file_analysis, pattern_info, llm_analysis, summary}
    └─ next_step: "generate"
    │
    ▼
[Generate Node]
    │
    ├─ generated_code: "完整的 Python 代码..."
    └─ next_step: "validate"
    │
    ▼
[Validate Node]
    │
    ├─ validation_result: {valid, syntax_valid, structure_check, ...}
    └─ next_step: "finalize" 或 "generate"
    │
    ├─→ 如果 next_step == "generate" 且 regenerate_count < 2
    │   └─→ regenerate_count += 1
    │   └─→ 返回 [Generate Node]
    │
    └─→ 如果 next_step == "finalize"
        └─→ [Finalize Node]
            └─→ 保存代码文件
            └─→ 保存记忆系统
            └─→ 结束
```

---

## 8. 配置和部署

### 8.1 LLM 配置

配置文件：`config/llm_config.toml`

```toml
model_provider = "chrisapi"
model = "gpt-5"
model_reasoning_effort = "high"
disable_response_storage = true
preferred_auth_method = "apikey"

[model_providers.chrisapi]
name = "chrisapi"
base_url = "https://chrisapius.top/v1"
wire_api = "responses"
API_KEY = "your-api-key-here"
```

### 8.2 项目结构

```
ai-agents/
├── code_gen/
│   ├── src/
│   │   └── log_parser_agent/
│   │       ├── __init__.py
│   │       ├── cli.py
│   │       ├── main.py
│   │       ├── workflow.py
│   │       └── core/
│   │           ├── __init__.py
│   │           ├── llm_client.py
│   │           ├── agents/
│   │           ├── tools/
│   │           └── memory/
│   ├── config/
│   │   └── llm_config.toml
│   ├── converters/
│   │   └── by_name/
│   ├── data/
│   │   ├── input/          # 原始文件（内网）
│   │   └── desensitized/   # 脱敏文件（外网）
│   ├── output/
│   │   └── json/
│   ├── scripts/
│   │   └── desensitize.py
│   ├── docs/
│   ├── requirements.txt
│   ├── setup.py
│   └── README.md
```

### 8.3 安装和部署

#### 8.3.1 安装依赖

```bash
cd code_gen
pip install -r requirements.txt
```

或者使用 setup.py：

```bash
pip install -e .
```

#### 8.3.2 配置 LLM

1. 编辑 `config/llm_config.toml`
2. 设置正确的 API_KEY 和 base_url

#### 8.3.3 测试连接

```bash
python -c "from log_parser_agent.core.llm_client import test_llm_connection; test_llm_connection()"
```

---

## 9. 扩展和优化

### 9.1 扩展点

#### 9.1.1 添加新的数据模式

1. 在 `pattern_detector.py` 中添加新的检测逻辑
2. 在 `code_generator.py` 中添加对应的代码生成模板
3. 更新 `detect_pattern_type()` 函数的返回值

#### 9.1.2 添加新的工具

1. 在 `tools/` 目录下创建新的工具模块
2. 在 `tools/__init__.py` 中导出
3. 在相应的 Agent 中使用

#### 9.1.3 添加新的 Agent

1. 在 `agents/` 目录下创建新的 Agent 类
2. 在 `workflow.py` 中添加新的节点
3. 更新工作流图

### 9.2 性能优化

#### 9.2.1 文件分析优化

- 使用采样策略，避免读取整个大文件
- 并行处理多个文件（未来扩展）

#### 9.2.2 LLM 调用优化

- 缓存常用分析结果
- 批量处理多个文件（未来扩展）

#### 9.2.3 记忆系统优化

- 限制记忆大小，避免无限增长
- 使用数据库存储记忆（未来扩展）

---

## 10. 总结

### 10.1 系统特点

1. **多 Agent 协同**：三个专门的 Agent 分工明确，协同工作
2. **智能分析**：结合规则检测和 LLM 分析，提高准确性
3. **代码质量保证**：多层验证机制，确保生成代码的质量
4. **记忆系统**：记录成功模式，不断提高生成质量
5. **版本管理**：自动管理代码版本，保留历史记录

### 10.2 使用场景

- 批量处理非结构化日志文件
- 需要将日志文件转换为结构化 JSON
- 需要自动化生成转换代码
- 需要保持代码质量和一致性

### 10.3 未来改进方向

1. 支持更多数据格式和模式
2. 支持批量处理多个文件
3. 改进记忆系统，使用数据库存储
4. 添加更多的代码质量检查
5. 支持自定义代码模板
6. 添加 Web UI 界面

---

## 附录

### A. 术语表

- **Agent**：智能代理，负责执行特定任务
- **LangGraph**：LangChain 提供的状态机编排框架
- **LLM**：大语言模型（Large Language Model）
- **模式检测**：识别日志文件中的数据组织模式
- **记忆系统**：记录和检索历史成功模式
- **状态机**：用于管理工作流状态转换的机制

### B. 参考文档

- [LangGraph 文档](https://langchain-ai.github.io/langgraph/)
- [LangChain 文档](https://python.langchain.com/)
- [Python argparse 文档](https://docs.python.org/3/library/argparse.html)

### C. 版本历史

- **v1.0.0**：初始版本，支持基本的日志文件分析和代码生成功能

---

