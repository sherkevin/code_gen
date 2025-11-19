# 日志解析代码生成器 Agent 系统

## 概述

这是一个基于 LangGraph 的多 Agent 协同系统，用于分析非结构化日志文件（.rpt、.text 等），并自动生成专门用于将该类文件转换为结构化 JSON 的 Python 代码。

## 项目结构

```
ETL/
├── src/                           # 源代码目录
│   └── log_parser_agent/          # 主包
│       ├── __init__.py
│       ├── cli.py                 # 命令行入口
│       ├── main.py                 # 模块入口
│       ├── workflow.py             # LangGraph 工作流
│       ├── critic_cli.py          # Critic命令入口
│       └── core/                   # 核心功能模块
│           ├── __init__.py
│           ├── llm_client.py      # LLM 客户端
│           ├── agents/             # Agent 实现
│           │   ├── analyzer_agent/     # 分析Agent目录
│           │   │   ├── analyzer.py    # 分析Agent主文件（包含路由功能）
│           │   │   └── critic.py      # AnalyzerCritic（块拆分质量评估）
│           │   ├── tabular_agent/     # 表格专用Agent目录
│           │   │   ├── tabular.py     # TabularAgent主文件
│           │   │   └── critic.py      # TabularCritic（代码生成质量评估）
│           │   ├── kv_agent/          # 键值对专用Agent目录
│           │   │   ├── kv.py          # KVAgent主文件
│           │   │   └── critic.py      # KVCritic（代码生成质量评估）
│           │   ├── description_agent/ # 描述性专用Agent目录
│           │   │   ├── description.py # DescriptionAgent主文件
│           │   │   └── critic.py      # DescriptionCritic（代码生成质量评估）
│           │   ├── validator_agent/   # 验证Agent目录
│           │   │   └── validator.py    # ValidatorAgent主文件
│           │   ├── generator_agent/    # 代码生成Agent目录
│           │   │   └── generator.py    # GeneratorAgent主文件
│           │   └── critic_agent/      # 全局评判Agent目录
│           │       └── critic.py     # CriticAgent（整体代码质量评估）
│           ├── templates/          # 提示词模板和输入输出格式指南
│           │   ├── common/         # 核心转换规则
│           │   │   ├── prompt.py       # 通用转换规则
│           │   │   └── output.json     # 输出格式模板
│           │   └── agents/         # 按Agent类别分类
│           │       ├── analyzer/
│           │       │   └── input.md     # 分析Agent输入格式规范
│           │       ├── tabular/
│           │       │   ├── prompts.py   # 表格Agent提示词
│           │       │   ├── input.md     # 表格Agent输入格式规范
│           │       │   └── output.json  # 表格Agent输出格式示例
│           │       ├── kv/
│           │       │   ├── prompts.py   # KV Agent提示词
│           │       │   ├── input.md     # KV Agent输入格式规范
│           │       │   └── output.json  # KV Agent输出格式示例
│           │       ├── description/
│           │       │   ├── prompts.py   # 描述Agent提示词
│           │       │   ├── input.md     # 描述Agent输入格式规范
│           │       │   └── output.json  # 描述Agent输出格式示例
│           │       └── critic/
│           │           └── prompts.py   # Critic Agent提示词
│           ├── tools/              # 工具模块
│           │   ├── file_analyzer.py
│           │   ├── pattern_detector.py
│           │   ├── code_generator.py
│           │   ├── code_validator.py
│           │   ├── code_extractor.py    # 代码提取工具
│           │   ├── code_parser.py       # 代码块解析工具
│           │   ├── critic_parser.py      # Critic反馈解析工具
│           │   ├── conversation_logger.py # 对话记录工具
│           │   └── llm_wrapper.py       # LLM包装器（自动记录）
│           ├── utils/              # 工具函数模块
│           │   ├── logger.py            # 日志配置模块
│           │   ├── path_utils.py        # 路径工具模块
│           │   └── config.py            # 配置管理模块
│           └── memory/            # 记忆系统
│               └── conversation_memory.py
├── handler/                       # 外部API接口模块
│   ├── handler.py                # 主要API接口实现
│   │   ├── generate_script()      # 生成转换器脚本接口
│   │   ├── convert_file()         # 使用脚本转换文件接口
│   │   └── optimize_script()     # 根据反馈优化脚本接口
│   └── handler_test.py           # Handler模块测试文件
├── config/                        # 配置文件
│   └── llm_config.toml            # LLM 配置
├── converters/                    # 生成的转换器代码
│   ├── tmp/                       # 临时生成的代码（每次运行创建唯一文件夹）
│   │   └── run_{timestamp}_{filename}/
│   │       ├── split_block_script.py    # split_block函数脚本（AnalyzerAgent生成）
│   │       ├── table_script.py          # 表格处理脚本（TabularAgent生成）
│   │       ├── kv_script.py             # 键值对处理脚本（KVAgent生成）
│   │       ├── descriptivetext_script.py  # 描述性文本处理脚本（DescriptionAgent生成）
│   │       └── merged_converter.py      # 合并后的完整转换器脚本
│   └── by_name/                   # 按文件名组织（最终保存位置）
│       ├── test_mask/
│       │   └── test_mask_converter.py
│       └── test/
│           └── test_converter.py
├── log/                           # 日志目录（每次运行创建唯一文件夹）
│   └── run_{timestamp}_{filename}/
│       ├── analyze_input.json           # AnalyzerAgent的输入
│       ├── analyze_output.json          # AnalyzerAgent的输出
│       ├── split_blocks_input.json      # 块拆分节点的输入
│       ├── split_blocks_output.json     # 块拆分节点的输出
│       ├── blocks.json                  # 完整的块拆分结果（AnalyzerCritic的主要输入）
│       ├── group_blocks_input.json      # 块分组节点的输入
│       ├── group_blocks_output.json     # 块分组节点的输出
│       ├── generate_input.json          # 代码生成节点的输入
│       ├── generate_output.json         # 代码生成节点的总体输出
│       ├── table_agent_input.json       # TabularAgent的输入（TabularCritic可读取）
│       ├── table_agent_output.json      # TabularAgent的输出（TabularCritic可读取）
│       ├── kv_agent_input.json          # KVAgent的输入（KVCritic可读取）
│       ├── kv_agent_output.json         # KVAgent的输出（KVCritic可读取）
│       ├── descriptivetext_agent_input.json   # DescriptionAgent的输入（DescriptionCritic可读取）
│       ├── descriptivetext_agent_output.json  # DescriptionAgent的输出（DescriptionCritic可读取）
│       ├── merge_input.json             # 脚本合并节点的输入
│       ├── merge_output.json            # 脚本合并节点的输出
│       ├── validate_input.json          # 验证节点的输入
│       ├── validate_output.json         # 验证节点的输出
│       └── conversations.json           # 所有Agent与LLM的对话记录
├── data/                          # 数据目录
│   ├── input/                     # 原始输入文件（内网敏感数据，不对外）
│   └── desensitized/              # 脱敏后的文件（用于外网 Agent 处理）
├── output/                        # 输出数据目录
│   └── json/                      # 转换后的 JSON 文件
├── scripts/                       # 工具脚本
│   └── desensitize.py             # 数据脱敏脚本
├── tests/                         # 测试目录
├── docs/                          # 文档目录
│   └── 设计文档.md                # 详细设计文档
├── requirements.txt               # 依赖列表
├── setup.py                      # 安装配置
└── README.md                     # 本文件
```

## 安装

1. 安装依赖：

```bash
pip install -r requirements.txt
```

或者使用 setup.py 安装：

```bash
pip install -e .
```

2. 确保 LLM 配置文件存在：`config/llm_config.toml`

### LLM 配置说明

系统支持动态配置多个LLM提供商，目前支持：

- **阿里云百炼** (`aliyun`): 通义千问系列模型
- **chrisapi** (`chrisapi`): 兼容OpenAI API的提供商

配置文件格式：
```toml
# 指定使用的提供商
model_provider = "aliyun"  # 或 "chrisapi"
model = "qwen-max-latest"  # 或其他模型名

[model_providers.aliyun]
name = "aliyun"
base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1"
API_KEY = "your-api-key"

[model_providers.chrisapi]
name = "chrisapi"
base_url = "https://chrisapius.top/v1"
API_KEY = "your-api-key"
```

**切换提供商**：只需修改 `model_provider` 字段，代码会自动适配，无需修改程序逻辑。

## 数据目录说明

项目使用两个数据目录来管理不同阶段的文件：

### data/input/ - 原始输入文件目录
- **用途**：存放来自内网的原始日志文件（包含敏感信息）
- **特点**：不应直接用于外网 Agent 处理
- **文件类型**：`.rpt`, `.text`, `.log` 等
- **安全级别**：内网敏感数据

### data/desensitized/ - 脱敏文件目录
- **用途**：存放经过脱敏处理的日志文件
- **特点**：已去除敏感信息，可安全用于外网 Agent 分析
- **生成方式**：通过 `scripts/desensitize.py` 对原始文件脱敏生成
- **处理对象**：用于生成转换器代码（Agent 处理）

## 完整工作流程

系统采用内网/外网分离的安全架构，确保敏感数据安全。整个流程分为三个阶段：

### 阶段1：数据准备（内网环境）

1. **放置原始文件**
   ```bash
   # 将原始日志文件放到 input 目录
   cp /path/to/original/log.rpt data/input/test_mask.rpt
   ```

2. **生成脱敏文件**
   ```bash
   # 使用脱敏工具生成脱敏文件
   python scripts/desensitize.py data/input/test_mask.rpt data/desensitized/test_mask.rpt

   # 或批量处理
   for file in data/input/*.rpt; do
       python scripts/desensitize.py "$file" "data/desensitized/$(basename $file)"
   done
   ```

3. **验证脱敏结果**
   ```bash
   # 检查脱敏文件是否生成
   ls -lh data/desensitized/
   ```

### 阶段2：生成转换器（外网环境）

4. **传输脱敏文件到外网**
   - 将 `data/desensitized/` 目录中的文件传输到外网环境

5. **Agent智能分析格式并生成转换器**
   ```bash
   # Agent自动识别文件格式并选择专用处理Agent
   python -m log_parser_agent.cli data/desensitized/test_mask.rpt -v
   ```
   ```bash
   python -m src.log_parser_agent.cli data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt -v
   ```
   
   工作流程（块拆分架构 + Critic迭代优化）：
   - **分析阶段**：AnalyzerAgent分析文件结构，识别格式模式
   - **块拆分阶段**：AnalyzerAgent将文件拆分为格式块（KeyValues、Table、DescriptiveText），使用AnalyzerCritic迭代优化（最多3次，阈值80分），并生成split_block函数（用于运行时动态识别块）
   - **块分组阶段**：按blockType分组块
   - **代码生成阶段**：各专用Agent为每个blockType生成一个通用处理函数，使用各自的Critic迭代优化（最多3次，阈值80分）
   - **脚本合并阶段**：ScriptMerger合并split_block函数和所有生成的脚本，生成主转换函数（运行时调用split_block动态生成blocks_config）
   - **验证阶段**：使用确定性验证执行代码，捕获具体错误
   - **修正阶段**：如果验证失败，基于错误信息进行针对性修正（最多3-5次重试）
   
   **关键特性**：生成的转换器脚本可以处理同一类文件格式的所有文件（长度不同但格式相同），而非仅处理单个文件

6. **生成专用转换器**
   生成的转换器将保存在：`converters/by_name/test_mask/test_mask_converter.py`

7. **传输转换器代码回内网**
   - 将生成的转换器代码传回内网环境

### 阶段3：数据转换（内网环境）

8. **使用转换器处理原始文件**
   ```bash
   # 在内网环境，使用转换器处理原始文件
   python converters/by_name/test_mask/test_mask_converter.py \
       data/input/test_mask.rpt \
       output/json/test_mask.json
   ```

9. **验证输出结果**
   ```bash
   # 检查生成的 JSON 文件
   cat output/json/test_mask.json | head -20
   ```

### 工作流程图

```
内网环境                          外网环境
─────────────────────────────────────────────────────
1. 原始文件
   data/input/test_mask.rpt
   (敏感数据)
           │
           │ 2. 脱敏处理
           ├─────────────────┐
           │                 │
           ▼                 │
   data/desensitized/        │
   test_mask.rpt             │
   (脱敏数据)                │
           │                 │
           │ 3. 传输到外网    │
           └─────────────────►
                              │
                              │ 4. AnalyzerAgent分析并拆分块
                              │    (识别KeyValues/Table/DescriptiveText)
                              │
                              ▼
                              │ 5. 按类型分组块
                              │
                              ▼
                              │ 6. 专用Agent生成代码
                              │    TabularAgent/KVAgent/
                              │    DescriptionAgent
                              │    (每个类型生成一个通用函数)
                              │
                              ▼
                              │ 7. ScriptMerger合并脚本
                              │    (读取blocks JSON动态调用)
                              │
                              ▼
                              converters/by_name/
                              test_mask/
                              test_mask_converter.py
                              │
                              │ 6. 传输回内网
                              │
           ◄──────────────────┘
           │
           │ 7. 使用转换器
           │
           ▼
   output/json/test_mask.json
   (结构化 JSON)
```

### 安全注意事项

1. **数据安全**
   - 永远不要将 `data/input/` 中的原始文件传输到外网
   - 只使用 `data/desensitized/` 中的文件进行外网处理

2. **文件对应关系**
   - 保持 `input/` 和 `desensitized/` 中的文件名一致，便于追踪

3. **转换器使用**
   - 生成的转换器在内网处理原始文件，而不是脱敏文件
   - 这样可以确保输出的 JSON 包含完整的原始数据

4. **批量处理**
   - 对于多个文件，建议使用脚本批量处理
   - 保持目录结构清晰，便于管理

## 使用方法

### 命令行参数

| 参数 | 类型 | 必需 | 说明 |
|------|------|------|------|
| `input` | 位置参数 | 是 | 输入日志文件路径（.rpt, .text 等） |
| `-o, --output` | 可选 | 否 | 输出的 Python 代码文件路径（默认：`converters/by_name/{filename}/{filename}_converter.py`） |
| `--config` | 可选 | 否 | LLM 配置文件路径（默认：`config/llm_config.toml`） |
| `--memory-file` | 可选 | 否 | 记忆存储文件路径（可选，启用记忆系统） |
| `--fast` | 标志 | 否 | 快速模式：跳过验证阶段，提升生成速度（默认） |
| `--specific` | 标志 | 否 | 特定模式：包含完整的验证和修正流程 |
| `-v, --verbose` | 标志 | 否 | 启用详细输出 |

### 使用方式

**方式1：作为 Python 模块运行（推荐）**

```bash
# 快速模式（默认）：跳过验证，快速生成
python -m log_parser_agent.cli data/desensitized/test_mask.rpt

# 特定模式：包含完整验证和修正流程
python -m log_parser_agent.cli data/desensitized/test_mask.rpt --specific

# 指定输出路径
python -m log_parser_agent.cli data/desensitized/test_mask.rpt -o converters/custom/converter.py

# 启用详细输出和记忆系统
python -m log_parser_agent.cli data/desensitized/test_mask.rpt -v --memory-file .memory/test_mask.json

# 指定自定义配置文件
python -m log_parser_agent.cli data/desensitized/test_mask.rpt --config config/custom_llm_config.toml
```

**方式2：使用命令行工具（如果已安装且 PATH 配置正确）**

```bash
# 快速模式（默认）
log-parser-agent data/desensitized/test_mask.rpt

# 特定模式
log-parser-agent data/desensitized/test_mask.rpt --specific

# 指定输出路径
log-parser-agent data/desensitized/test_mask.rpt -o converters/custom/converter.py

# 启用详细输出
log-parser-agent data/desensitized/test_mask.rpt -v
```

> **注意**：如果 `log-parser-agent` 命令不可用，可以：
> - 使用方式1（推荐，更可靠）
> - 执行 `hash -r` 重新加载命令缓存
> - 重新打开终端窗口
> - 确保 `~/.local/bin` 已添加到 PATH 环境变量中

### 快速开始示例

#### 完整工作流程示例

```bash
# 1. 准备脱敏文件（内网）
python scripts/desensitize.py data/input/test_mask.rpt data/desensitized/test_mask.rpt

# 2. 生成转换器（外网）- 快速模式（默认）
python -m log_parser_agent.cli data/desensitized/test_mask.rpt -v

# 或使用特定模式（包含验证）
python -m log_parser_agent.cli data/desensitized/test_mask.rpt --specific -v

# 3. 使用转换器（内网）
python converters/by_name/test_mask/test_mask_converter.py \
    data/input/test_mask.rpt \
    output/json/test_mask.json
```

#### 详细示例（带路由信息）

```bash
# 启用详细输出查看路由过程
python -m log_parser_agent.cli data/desensitized/test_mask.rpt -v

# 输出示例：
# 🔀 [路由 Agent] 开始分析文件格式...
# ✓ [路由 Agent] 路由完成: tabular -> tabular_agent
# 📊 [表格 Agent] 开始生成表格格式专用代码...
# ✓ [表格 Agent] 代码生成完成
```

### 使用生成的转换器

生成的转换器代码位于 `converters/by_name/{filename}/` 目录下。

> **重要**：
> - 生成的转换器应该在内网环境中使用，处理原始文件（`data/input/`），而不是脱敏文件
> - 如果多次生成同一文件的转换器，会使用版本号区分（`_v0`, `_v1`...），请使用最新版本

**转换器使用方法**：

```bash
# 在内网环境：使用生成的转换器处理原始文件
# 注意：如果生成了多个版本，请使用最新版本号（如 _v1, _v2）
python converters/by_name/test_mask/test_mask_converter.py data/input/test_mask.rpt output/json/test_mask.json

# 或使用带版本号的文件名：
python converters/by_name/test_mask/test_mask_converter_v1.py data/input/test_mask.rpt output/json/test_mask.json
```

**转换器输出格式**：

生成的转换器会将日志文件转换为结构化 JSON，包含以下字段：
- `metadata`: 元数据信息（文件路径、行数、统计信息等）
- `sections`: 节段信息数组（包含标题、分隔符、数据等）
- `data`: 键值对数据数组
- `tables`: 表格数据数组（包含标题、说明、表头、行数据）
- `footer_text`: 结尾文本数组

转换器支持的命令行参数：
- `input`: 输入文件路径（必需）
- `output`: 输出 JSON 文件路径（必需）
- `-v, --verbose`: 启用详细日志输出

## Critic命令：根据反馈优化代码

`critic`命令允许您根据评判反馈优化现有转换器代码，实现分块优化和最小化修改。

### Critic命令参数

| 参数 | 类型 | 必需 | 说明 |
|------|------|------|------|
| `converter_file` | 位置参数 | 是 | 现有转换器文件路径 |
| `--feedback, -f` | 可选 | 是 | 评判反馈文件路径（Markdown格式） |
| `-o, --output` | 可选 | 否 | 输出文件路径（默认：自动创建新版本） |
| `--config` | 可选 | 否 | LLM 配置文件路径（默认：`config/llm_config.toml`） |
| `-v, --verbose` | 标志 | 否 | 启用详细输出 |

### 评判反馈格式

评判反馈文件应为Markdown格式，包含以下章节：

> **提示**：可以使用模板文件 `src/log_parser_agent/core/templates/common/critic.md` 作为起点。

```markdown
## 整体评价
整体代码的评价和改进建议...

## 表格评价
表格处理部分的评价和改进建议...

## KV评价
键值对处理部分的评价和改进建议...

## 描述评价
描述性文本处理部分的评价和改进建议...
```

**注意**：
- 章节标题支持中英文（`## 整体评价` / `## Overall`）
- 可以只包含需要优化的部分，不需要所有章节
- 每个章节的内容应该具体说明需要改进的地方

### Critic命令使用示例

**方式1：作为 Python 模块运行（推荐）**

```bash
# 基本用法（自动创建新版本）
python -m log_parser_agent.critic_cli \
    converters/by_name/test_mask/test_mask_converter.py \
    --feedback feedback.md

# 指定输出路径
python -m log_parser_agent.critic_cli \
    converters/by_name/test_mask/test_mask_converter.py \
    --feedback feedback.md \
    -o converters/new_version.py

# 启用详细输出
python -m log_parser_agent.critic_cli \
    converters/by_name/test_mask/test_mask_converter.py \
    --feedback feedback.md \
    -v
```

**方式2：使用命令行工具（如果已安装）**

```bash
# 基本用法
critic converters/by_name/test_mask/test_mask_converter.py --feedback feedback.md

# 启用详细输出
critic converters/by_name/test_mask/test_mask_converter.py --feedback feedback.md -v
```

### 代码块标记说明

生成的转换器代码包含代码块标记，用于识别不同部分：

- `# SECTION: TABLE_START` / `# SECTION: TABLE_END` - 表格处理部分
- `# SECTION: KV_START` / `# SECTION: KV_END` - 键值对处理部分
- `# SECTION: DESCRIPTION_START` / `# SECTION: DESCRIPTION_END` - 描述性文本处理部分
- `# SECTION: METADATA_START` / `# SECTION: METADATA_END` - 元数据处理部分
- `# SECTION: MAIN_START` / `# SECTION: MAIN_END` - 主函数部分

**工作原理**：
1. Critic命令解析代码块标记，识别不同部分
2. 根据评判反馈，调用相应的Agent优化对应代码块
3. 只修改反馈中提到的部分，保持其他代码不变
4. 自动创建新版本保存优化后的代码

**优化特点**：
- **分块优化**：不同Agent只优化自己负责的部分
- **最小化修改**：只修改必要的代码，保持其他部分不变
- **上下文保持**：优化时考虑完整代码上下文，确保兼容性
- **版本管理**：自动创建新版本，保留历史版本

## 工作流程（块拆分架构 + Critic迭代优化）

### 核心工作流

**工作流顺序**：`analyze -> split_blocks -> group_blocks -> generate -> merge -> validate -> (regenerate/finalize)`

**特点**：
- ✅ **块拆分架构**：文件先拆分为格式块，每个块独立处理
- ✅ **Critic迭代优化**：每个Agent使用自己的Critic进行迭代优化（最多3次，阈值80分）
- ✅ **分类型生成**：为每个blockType生成一个通用处理函数
- ✅ **动态合并**：根据blocks JSON动态调用对应函数
- ✅ **质量保证**：包含完整的验证和修正流程

### 详细流程说明

#### 1. Analyze阶段
- **Agent**: AnalyzerAgent
- **功能**: 分析文件结构，识别格式模式
- **输出**: 文件分析结果（包含routing信息）

#### 2. Split Blocks阶段（带Critic迭代）
- **Agent**: AnalyzerAgent + AnalyzerCritic
- **功能**: 将文件拆分为格式块（KeyValues、Table、DescriptiveText）
- **Critic迭代**: 
  - 最多迭代3次
  - 评分阈值：80分
  - 如果评分低于阈值，根据建议重新拆分
- **输出**: blocks列表和blocks.json文件（保存到log目录）

#### 3. Group Blocks阶段
- **功能**: 按blockType分组块
- **输出**: grouped_blocks字典（{blockType: [blocks...]}）

#### 4. Generate阶段（带Critic迭代）
- **Agents**: TabularAgent + TabularCritic, KVAgent + KVCritic, DescriptionAgent + DescriptionCritic
- **功能**: 为每个blockType生成一个通用处理函数
  - `process_table_block(content: str) -> Dict`
  - `process_keyvalues_block(content: str) -> Dict`
  - `process_descriptivetext_block(content: str) -> Dict`
- **Critic迭代**:
  - 每个Agent使用自己的Critic
  - 最多迭代3次
  - 评分阈值：80分
  - 如果评分低于阈值，根据建议重新生成代码
- **输出**: 生成的脚本文件（保存到tmp目录）

#### 5. Merge阶段
- **工具**: ScriptMerger
- **功能**: 
  - 读取blocks.json文件
  - 合并所有生成的脚本
  - 生成主转换函数`convert_to_json()`，根据blocks JSON动态调用对应函数
- **输出**: 合并后的完整脚本（保存到tmp目录）

#### 6. Validate阶段
- **Agent**: ValidatorAgent
- **功能**: 执行代码并验证输出格式
- **输出**: 验证结果（包含错误信息）

#### 7. Regenerate/Finalize阶段
- **条件路由**: 
  - 如果验证通过 → Finalize（保存最终代码）
  - 如果验证失败 → Regenerate（重新生成，最多3-5次）
- **Finalize**: 保存最终代码到converters/by_name目录

### Critic范式说明

系统采用**分布式Critic架构**，每个Agent都有自己的Critic：

1. **AnalyzerCritic**（在AnalyzerAgent中）
   - **评估对象**: 块拆分结果
   - **评估时机**: `split_into_blocks`方法中
   - **迭代逻辑**: 最多3次，评分阈值80分
   - **数据来源**: 
     - `result`参数包含块拆分结果
     - `log/run_{timestamp}_{filename}/blocks.json` - 完整的块拆分结果（推荐读取）
     - `converters/tmp/run_{timestamp}_{filename}/split_block_script.py` - 生成的split_block函数（可选）

2. **TabularCritic**（在TabularAgent中）
   - **评估对象**: 生成的表格处理代码
   - **评估时机**: `_generate_block_based_code`方法中
   - **迭代逻辑**: 最多3次，评分阈值80分
   - **数据来源**:
     - `result["code"]` - 生成的代码字符串
     - `converters/tmp/run_{timestamp}_{filename}/table_script.py` - 完整的表格处理脚本（推荐读取）
     - `log/run_{timestamp}_{filename}/table_agent_input.json` - Agent的输入
     - `log/run_{timestamp}_{filename}/table_agent_output.json` - Agent的输出

3. **KVCritic**（在KVAgent中）
   - **评估对象**: 生成的键值对处理代码
   - **评估时机**: `_generate_block_based_code`方法中
   - **迭代逻辑**: 最多3次，评分阈值80分
   - **数据来源**:
     - `result["code"]` - 生成的代码字符串
     - `converters/tmp/run_{timestamp}_{filename}/kv_script.py` - 完整的键值对处理脚本（推荐读取）
     - `log/run_{timestamp}_{filename}/kv_agent_input.json` - Agent的输入
     - `log/run_{timestamp}_{filename}/kv_agent_output.json` - Agent的输出

4. **DescriptionCritic**（在DescriptionAgent中）
   - **评估对象**: 生成的描述性文本处理代码
   - **评估时机**: `_generate_block_based_code`方法中
   - **迭代逻辑**: 最多3次，评分阈值80分
   - **数据来源**:
     - `result["code"]` - 生成的代码字符串
     - `converters/tmp/run_{timestamp}_{filename}/descriptivetext_script.py` - 完整的描述性文本处理脚本（推荐读取）
     - `log/run_{timestamp}_{filename}/descriptivetext_agent_input.json` - Agent的输入
     - `log/run_{timestamp}_{filename}/descriptivetext_agent_output.json` - Agent的输出

5. **CriticAgent**（全局评判器）
   - **评估对象**: 最终合并后的完整代码
   - **评估时机**: 验证阶段后（可选）
   - **用途**: 整体代码质量评估和反馈
   - **数据来源**:
     - `converters/tmp/run_{timestamp}_{filename}/merged_converter.py` - 合并后的完整转换器脚本
     - `log/run_{timestamp}_{filename}/validate_output.json` - 验证结果

**Critic迭代模式**：
```python
for iteration in range(max_iterations):  # 最多3次
    # 生成/拆分
    result = agent.generate_or_split(...)
    
    # 调用Critic评估
    evaluation = agent.critic.evaluate(result, ...)
    score = evaluation.get("score", 0)
    suggestions = evaluation.get("suggestions", [])
    
    # 如果评分达到阈值，停止迭代
    if score >= threshold_score:  # 80分
        return result
    
    # 否则根据建议调整后继续迭代
    # 协作者需要实现根据suggestions调整的逻辑
```

**Critic数据获取**：
- Critic可以通过`kwargs`获取`log_dir`和`tmp_dir`路径（如果工作流传递了这些参数）
- 从这些路径读取输入输出JSON和中间代码文件
- 详细说明请参考`docs/critic-collaboration-guide.md`中的"Critic数据获取指南"章节

### 快速模式（--fast）

**工作流顺序**：`analyze -> split_blocks -> group_blocks -> generate -> merge -> finalize`

**特点**：
- ✅ **快速生成**：跳过验证阶段，直接生成代码
- ✅ **适合场景**：快速原型、格式简单的文件
- ⚠️ **注意事项**：生成的代码可能需要手动验证和调整

## 对话记录功能

系统会自动记录所有Agent与LLM的对话历史，保存到`log/`目录。

## 运行时文件结构

每次运行系统时，会创建两个唯一的目录来保存中间结果：

### 目录命名规则

**运行ID格式**: `run_{timestamp}_{filename}`

例如：
- 输入文件：`data/desensitized/test_mask.rpt`
- 运行ID：`run_20250118_135344_test_mask`
- 中间代码目录：`converters/tmp/run_20250118_135344_test_mask/`
- 日志目录：`log/run_20250118_135344_test_mask/`

### 中间代码目录 (`converters/tmp/`)

**路径**: `converters/tmp/run_{timestamp}_{filename}/`

**用途**: 保存每次运行生成的中间代码脚本文件

**包含的文件**:
- `split_block_script.py` - split_block函数脚本（AnalyzerAgent生成，用于运行时动态识别块）
- `table_script.py` - 表格处理脚本（TabularAgent生成，包含`process_table_block`函数）
- `kv_script.py` - 键值对处理脚本（KVAgent生成，包含`process_keyvalues_block`函数）
- `descriptivetext_script.py` - 描述性文本处理脚本（DescriptionAgent生成，包含`process_descriptivetext_block`函数）
- `merged_converter.py` - 合并后的完整转换器脚本（包含所有处理函数和split_block函数）

**文件含义**:
- 这些脚本是Agent生成的中间产物，用于处理特定类型的块
- `split_block_script.py`是AnalyzerAgent生成的，用于运行时动态识别文件中的块
- 其他脚本是各专用Agent生成的，每个脚本包含一个通用的处理函数
- `merged_converter.py`是最终合并后的脚本，可以独立运行转换文件

### 日志目录 (`log/`)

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

### 文件用途说明

**对于Critic协作者**：
- **输入输出JSON文件**：包含Agent的输入参数和输出结果，Critic可以读取这些文件获取完整的上下文信息
- **中间代码文件**：包含Agent生成的完整代码，Critic可以读取这些文件进行代码质量分析
- **blocks.json**：包含完整的块拆分结果，是AnalyzerCritic的主要输入数据源
- **conversations.json**：包含所有Agent与LLM的对话历史，可用于分析生成过程

**文件访问方式**：
- Critic可以通过`kwargs`获取`log_dir`和`tmp_dir`路径（如果工作流传递了这些参数）
- 或者从已知的JSON文件路径推断出log_dir和tmp_dir
- 详细说明请参考`docs/critic-collaboration-guide.md`

### 查看日志

```bash
# 查看最新的日志目录
ls -lt log/ | head -5

# 查看特定运行的blocks.json
cat log/run_20250118_135344_test_mask/blocks.json | jq '.blocks[0]'

# 查看对话记录
cat log/run_20250118_135344_test_mask/conversations.json | jq '.conversations[0]'
```

## 转换器存储规则

生成的转换器按以下规则存储：

- **默认方式**：按文件名组织
  - 路径：`converters/by_name/{filename}/{filename}_converter.py`
  - 示例：`converters/by_name/test_mask/test_mask_converter.py`

- **自定义方式**：使用 `-o` 参数指定任意路径

**版本号管理**：
  - 如果目标路径已存在同名转换器，系统会自动添加版本号（`_v0`, `_v1`, `_v2`...）以保留所有历史版本
  - 例如：`test_mask_converter.py` → `test_mask_converter_v0.py` → `test_mask_converter_v1.py`
  - 这样可以保留每次生成的结果，方便对比和改进

## 系统架构

- **框架**: LangGraph（多 Agent 状态机编排）
- **块拆分架构**:
  - **分析 Agent**: 分析日志文件结构、检测模式，并将文件拆分为格式块
  - **块拆分**: 将文件拆分为KeyValues、Table、DescriptiveText块，每个块包含元信息
  - **专用代码生成 Agent**:
    - **表格 Agent**: 生成`process_table_block`函数，处理表格格式块
    - **KV Agent**: 生成`process_keyvalues_block`函数，处理键值对格式块
    - **描述 Agent**: 生成`process_descriptivetext_block`函数，处理描述性文本块
  - **脚本合并**: ScriptMerger读取blocks JSON，动态调用对应函数
  - **验证 Agent**: 验证生成代码的语法和逻辑
- **Critic迭代优化**:
  - 每个Agent都有自己的Critic（AnalyzerCritic、TabularCritic、KVCritic、DescriptionCritic）
  - 在关键阶段进行迭代优化（最多3次，阈值80分）
- **LLM**: chrisapi 提供商，gpt-5 模型
- **记忆系统**: 追踪对话历史和相似日志格式的成功模式
- **输出格式示例**: 每个Agent使用output.json作为Few-shot示例指导代码生成

## 生成的代码特性

生成的 Python 代码包含：

- ✅ 命令行参数解析（argparse）
- ✅ 完整的错误处理和异常捕获
- ✅ 日志记录功能（logging 模块）
- ✅ 正确处理检测到的特定日志格式
- ✅ 最小化信息损失
- ✅ 结构合理的 JSON 输出
- ✅ 详细的代码注释和文档字符串

## 优化与改进

系统经过持续优化，确保生成代码能够完整保留原始日志文件的所有语义信息：

### 信息保留能力

1. **节段信息保留**
   - 识别并存储节段分隔符和标题（如 `-------------------- Section Title --------------------`）
   - 在 JSON 中添加 `sections` 字段，包含节段标题、分隔符和内容

2. **完整键名保留**
   - 支持包含空格的完整键名（如 `"BZ Etrk Hsrpgdbx Wxgbmucway Bjsosyhcanr"`）
   - 不再简化键名，避免信息丢失

3. **表格元数据保留**
   - 存储表格标题和说明文字
   - 在表格对象中添加 `title` 和 `description` 字段

4. **表格列完整映射**
   - 保留所有列，包括空列（第一列可能是空的）
   - 正确处理列数不匹配的情况，避免列错位

5. **结尾文本保留**
   - 在 JSON 中添加 `footer_text` 字段
   - 存储文件末尾的非结构化文本行

6. **文档结构保留**
   - 在 JSON 中体现原文件的逻辑结构和节段划分
   - 保留文档的层次关系

### 生成的 JSON 结构示例

```json
{
  "metadata": {
    "source_file": "input.rpt",
    "total_lines": 100,
    "sections_count": 2,
    "tables_count": 1
  },
  "sections": [
    {
      "title": "Section Title",
      "separator": "-------------------- Section Title --------------------",
      "data": [...],
      "tables": [...]
    }
  ],
  "tables": [
    {
      "title": "Table Title",
      "description": "Table description",
      "header": ["", "Column1", "Column2"],
      "rows": [...]
    }
  ],
  "footer_text": [
    {
      "line_number": 100,
      "text": "Footer text"
    }
  ]
}
```

## 开发

系统采用模块化设计，各个组件相对独立：

- **工具模块**: 提供基础功能（文件分析、模式检测等）
- **Agent 模块**:
  - **路由 Agent**: 实现智能格式识别和路由选择
  - **专用 Agent**: 针对不同文件格式优化的代码生成 Agent
  - **通用 Agent**: 分析和验证功能
- **Templates 模块**: 提示词模板系统
  - 按Agent类别组织（router/tabular/kv/description）
  - 支持变量替换和动态内容生成
  - 实现提示词与代码的完全分离
  - 包含核心转换规则，确保数据质量和一致性
- **工作流**: LangGraph 状态机编排整个流程

### 扩展新的文件格式

1. 在 `core/agents/{agent_type}/` 中创建新的专用 Agent 目录和文件
2. 创建对应的Critic文件（`{agent_type}/critic.py`）
3. 在 `core/templates/agents/{agent_type}/` 中创建对应的提示词模板和input.md、output.json
4. 在 `AnalyzerAgent` 的 `_detect_line_format` 方法中添加新的格式检测逻辑
5. 在 `workflow.py` 的 `generate_node` 中添加新的Agent调用
6. 更新相关文档

### 提示词模板管理

提示词模板采用分层架构设计：

- **目录结构**: `core/templates/agents/{agent_type}/prompts.py`
- **核心规则**: `core/templates/common/prompt.py` 包含所有Agent必须遵循的转换规则
- **变量替换**: 支持动态内容生成，如 `{base_code}`, `{total_lines}` 等
- **规则集成**: 每个Agent的prompt都会自动包含核心转换规则
- **版本控制**: 模板独立维护，支持快速迭代优化
- **测试验证**: 模板变更需要经过完整测试

#### 核心转换规则

所有Agent都必须遵循以下核心规则：
- **数据完整性**: 不遗漏任何原始数据，保持100%信息保留
- **顺序一致性**: 严格按照原始文件的内容顺序进行转换
- **可追溯性**: 确保数据的可验证性和追溯性

#### 输出格式规范

系统采用统一的分层输出格式：

**1. 单个Agent输出格式**：
- **Tabular Agent**: 输出 `Table` 类型数据块，包含表头和行数据
- **KV Agent**: 输出 `KeyValues` 类型数据块，包含键值对数据
- **Description Agent**: 输出 `DescriptiveText` 类型数据块，包含文本内容

**2. 主Agent组合格式**：
按照 `common/output.json` 的标准格式，将各Agent的数据块按原始文件顺序组合成完整的文档结构，包含 `fileName`、`header` 和 `sections`。

如需扩展功能，可以在相应模块中添加新的工具或 Agent。

## 性能优化

系统经过全面优化，大幅提升了运行效率和收敛速度：

### 确定性验证系统

- **快速验证**：使用确定性Python执行验证，验证时间从60-90秒降至1-5秒
- **详细反馈**：捕获stderr/stdout，提供具体的错误信息而非简单的"是/否"
- **部分成功支持**：识别部分成功的代码块，避免全盘否定

### 智能修正机制

- **针对性修正**：基于验证错误进行针对性代码修正，而非盲目重试
- **错误反馈**：将具体错误信息传递给Agent，实现精准修正
- **收敛速度**：从25次循环降至3-5次即可完成

### 路由优化

- **分析优先**：工作流顺序调整为 `analyze -> route -> generate`
- **基于分析结果路由**：RouterAgent优先使用AnalyzerAgent的详细分析结果
- **解决路由矛盾**：避免Router和Analyzer结果不一致导致的错误路由

### 文件采样优化

- **智能采样**：只采样前100行（头部识别）+ 中间随机100行（结构识别）+ 后50行（尾部识别）
- **Token减少**：分析阶段Token消耗从6880降至约2000-2500
- **速度提升**：分析时间从50秒降至约15-20秒

### LLM缓存

- **内存缓存**：使用InMemoryCache缓存重复的LLM调用
- **成本降低**：减少重复请求，降低API调用成本

### 智能重试机制

- **部分成功重试**：检测到部分成功时允许更多次重试（最多5次）
- **普通重试限制**：普通情况下最多重试3次
- **递归限制**：工作流递归限制提升至50次

## 日志系统

系统使用统一的日志系统记录运行信息，便于调试和问题排查。

### 日志配置

- **日志级别**：支持 DEBUG、INFO、WARNING、ERROR 四个级别
- **输出位置**：同时输出到控制台和日志文件
- **日志文件**：默认保存在 `log/` 目录，文件名为 `log_parser_agent.log`
- **日志轮转**：自动轮转，单个文件最大10MB，保留5个备份

### 日志级别说明

- **DEBUG**：详细的调试信息（如Token统计、耗时统计）
- **INFO**：一般信息（如工作流进度、Agent状态）
- **WARNING**：警告信息（如LLM调用失败、部分成功）
- **ERROR**：错误信息（如文件读取失败、代码生成失败）

### 查看日志

```bash
# 查看最新日志
tail -f log/log_parser_agent.log

# 查看错误日志
grep ERROR log/log_parser_agent.log

# 查看特定Agent的日志
grep "\[表格 Agent\]" log/log_parser_agent.log
```

## 故障排查

### 常见问题

#### 1. LLM初始化失败

**症状**：提示 "LLM 初始化失败"

**可能原因**：
- 配置文件路径错误
- API密钥未配置或无效
- 网络连接问题

**解决方法**：
```bash
# 检查配置文件是否存在
ls config/llm_config.toml

# 测试LLM连接
python -c "from log_parser_agent.core.llm_client import test_llm_connection; test_llm_connection()"

# 检查配置文件内容
cat config/llm_config.toml
```

#### 2. 代码生成失败

**症状**：工作流执行失败，提示代码生成错误

**可能原因**：
- 输入文件格式异常
- LLM响应格式不正确
- 代码提取失败

**解决方法**：
```bash
# 启用详细输出查看详细错误
log-parser-agent input_file.rpt -v

# 查看日志文件获取详细错误信息
tail -100 log/log_parser_agent.log

# 检查输入文件格式
head -50 input_file.rpt
```

#### 3. 验证失败

**症状**：代码验证未通过，多次重试后仍失败

**可能原因**：
- 生成的代码存在语法错误
- 代码逻辑错误
- 输入文件格式与预期不符

**解决方法**：
```bash
# 使用特定模式查看详细验证信息
log-parser-agent input_file.rpt --specific -v

# 查看验证错误详情
grep "验证" log/log_parser_agent.log

# 手动测试生成的代码
python converters/by_name/xxx/xxx_converter.py input_file.rpt output.json
```

#### 4. 路径计算错误

**症状**：输出路径不正确或文件保存失败

**可能原因**：
- 项目根目录识别错误
- 路径权限问题

**解决方法**：
```bash
# 检查输出目录权限
ls -ld converters/by_name/

# 手动指定输出路径
log-parser-agent input_file.rpt -o custom/path/converter.py
```

#### 5. 临时文件清理失败

**症状**：日志中出现临时文件清理警告

**可能原因**：
- 文件系统权限问题
- 文件被其他进程占用

**解决方法**：
- 检查日志中的具体错误信息
- 手动清理临时文件（通常在系统临时目录）
- 检查磁盘空间是否充足

### 调试技巧

1. **启用详细输出**：使用 `-v` 参数查看详细执行过程
2. **查看日志文件**：检查 `log/log_parser_agent.log` 获取详细错误信息
3. **检查对话记录**：查看 `log/{filename}_{timestamp}.log` 了解LLM交互详情
4. **使用特定模式**：使用 `--specific` 模式获取完整的验证和修正流程

## 注意事项

1. 系统支持多个LLM提供商（阿里云百炼、chrisapi等），通过配置文件动态切换
2. 生成的代码针对特定的日志格式优化，可能需要根据实际情况调整
3. 记忆系统可以存储成功模式，提高后续生成代码的质量
4. 验证系统使用确定性执行验证，确保代码能够实\begin{flushright}际运行
5. 日志系统自动记录所有运行信息，便于问题排查和性能分析

## Handler模块：外部API接口

Handler模块提供了三个统一的API接口，用于外部系统集成和程序化调用。

### 模块位置

```
handler/
├── handler.py          # 主要API接口实现
└── handler_test.py     # 测试文件
```

### 接口说明

#### 1. generate_script - 生成转换器脚本

根据输入的日志文件，自动生成Python转换器脚本。

```python
from handler.handler import generate_script

# 基本用法：快速模式生成脚本
success, script_path = generate_script("data/desensitized/test_mask.rpt")
if success:
    print(f"脚本生成成功: {script_path}")
else:
    print(f"脚本生成失败: {script_path}")

# 特定模式，指定输出路径
success, script_path = generate_script(
    "data/desensitized/test_mask.rpt",
    mode="specific",
    output_path="converters/custom/my_converter.py"
)
```

**参数说明**：
- `input_file`: 待处理的日志文件路径（相对于项目根目录）
- `mode`: 处理模式，`"fast"`（快速，默认）或 `"specific"`（完整验证）
- `output_path`: 脚本输出路径（可选，默认自动生成）
- `config_path`: LLM配置文件路径（可选，默认使用 `config/llm_config.toml`）
- `verbose`: 是否启用详细输出（默认False）

**返回值**：
- `(True, script_path)`: 成功时返回脚本路径
- `(False, error_message)`: 失败时返回错误信息

#### 2. convert_file - 使用脚本转换文件

执行生成的转换器脚本，将日志文件转换为JSON格式。

```python
from handler.handler import convert_file

# 基本用法：使用默认输出路径
success, output_file = convert_file(
    "converters/by_name/test_mask/test_mask_converter.py",
    "data/input/test_mask.rpt"
)
if success:
    print(f"转换成功: {output_file}")
else:
    print(f"转换失败: {output_file}")

# 指定输出路径
success, output_file = convert_file(
    "converters/by_name/test_mask/test_mask_converter.py",
    "data/input/test_mask.rpt",
    output_path="output/json/custom_output.json"
)
```

**参数说明**：
- `script_path`: 转换器脚本路径（相对于项目根目录）
- `input_file`: 待转换的原始日志文件路径（相对于项目根目录）
- `output_path`: 转换后的JSON文件输出路径（可选，默认 `output/json/{filename}.json`）
- `verbose`: 是否启用详细输出（默认False）

**返回值**：
- `(True, output_file_path)`: 成功时返回输出文件路径
- `(False, error_message)`: 失败时返回错误信息

#### 3. optimize_script - 根据反馈优化脚本

根据评判反馈优化现有转换器脚本，支持自动格式推断。

```python
from handler.handler import optimize_script

# 基本用法：快速模式优化
success, optimized_script = optimize_script(
    "feedback/critic_feedback.md",
    "converters/by_name/test_mask/test_mask_converter.py"
)
if success:
    print(f"优化成功: {optimized_script}")
else:
    print(f"优化失败: {optimized_script}")

# 特定模式，启用详细输出
success, optimized_script = optimize_script(
    "feedback/critic_feedback.md",
    "converters/by_name/test_mask/test_mask_converter.py",
    mode="specific",
    verbose=True
)
```

**参数说明**：
- `feedback_file`: 评判反馈文件路径（Markdown格式，相对于项目根目录）
- `script_path`: 待优化的转换器脚本路径（相对于项目根目录）
- `mode`: 优化模式，`"fast"`（快速，默认）或 `"specific"`（包含验证）
- `output_path`: 优化后的脚本输出路径（可选，默认自动创建新版本）
- `config_path`: LLM配置文件路径（可选）
- `verbose`: 是否启用详细输出（默认False）

**返回值**：
- `(True, optimized_script_path)`: 成功时返回优化后的脚本路径
- `(False, error_message)`: 失败时返回错误信息

**自动格式推断功能**：
- 如果代码中没有代码块标记，系统会自动：
  1. 从转换器脚本路径推断原始输入文件路径
  2. 使用格式分类器识别原始文件的格式类型
  3. 根据格式类型自动选择对应的Agent（TabularAgent/KVAgent/DescriptionAgent）
  4. 如果找不到原始文件，会从代码内容中推断格式类型

### 使用示例

完整的使用流程示例：

```python
from handler.handler import generate_script, convert_file, optimize_script

# 1. 生成转换器脚本
success, script_path = generate_script(
    "data/desensitized/test_mask.rpt",
    mode="fast",
    verbose=True
)
if not success:
    print(f"生成失败: {script_path}")
    exit(1)

print(f"脚本生成成功: {script_path}")

# 2. 使用脚本转换文件
success, output_file = convert_file(
    script_path,
    "data/input/test_mask.rpt",
    verbose=True
)
if not success:
    print(f"转换失败: {output_file}")
    exit(1)

print(f"转换成功: {output_file}")

# 3. 根据反馈优化脚本
success, optimized_script = optimize_script(
    "feedback/critic_feedback.md",
    script_path,
    mode="specific",
    verbose=True
)
if not success:
    print(f"优化失败: {optimized_script}")
    exit(1)

print(f"优化成功: {optimized_script}")
```

### 测试

使用 pytest 运行测试文件验证所有接口：

```bash
# 运行所有测试
pytest handler/handler_test.py -v

# 运行特定测试类
pytest handler/handler_test.py::TestGenerateScript -v

# 运行特定测试方法
pytest handler/handler_test.py::TestGenerateScript::test_generate_script_fast_mode -v

# 显示详细输出
pytest handler/handler_test.py -v -s

# 直接运行测试文件（使用pytest）
python handler/handler_test.py
```

**测试说明**：
- 测试使用 `data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt` 作为测试文件
- 测试会自动创建测试反馈文件 `handler/test_feedback.md`
- 测试包括三个主要接口的功能测试和错误处理测试
- 测试还包括集成测试，验证完整的工作流程

### 注意事项

1. **路径格式**：所有路径参数都是相对于项目根目录的路径
2. **错误处理**：所有函数都返回 `(bool, str)` 元组，便于统一错误处理
3. **日志系统**：使用统一的日志系统，支持详细输出模式
4. **版本管理**：自动处理文件版本，避免覆盖现有文件
5. **格式推断**：`optimize_script` 支持自动格式推断，即使代码中没有代码块标记也能正常工作

## 测试 LLM 连接

```bash
python -c "from log_parser_agent.core.llm_client import test_llm_connection; test_llm_connection()"
```

