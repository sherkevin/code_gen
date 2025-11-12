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
│       └── core/                   # 核心功能模块
│           ├── __init__.py
│           ├── llm_client.py      # LLM 客户端
│           ├── agents/             # Agent 实现
│           │   ├── analyzer_agent.py
│           │   ├── generator_agent.py
│           │   └── validator_agent.py
│           ├── tools/              # 工具模块
│           │   ├── file_analyzer.py
│           │   ├── pattern_detector.py
│           │   ├── code_generator.py
│           │   └── code_validator.py
│           └── memory/            # 记忆系统
│               └── conversation_memory.py
├── config/                        # 配置文件
│   └── llm_config.toml            # LLM 配置
├── converters/                    # 生成的转换器代码
│   ├── by_type/                   # 按文件类型组织
│   │   ├── rpt/
│   │   └── text/
│   └── by_name/                   # 按文件名组织（默认）
│       ├── test_mask/
│       │   └── test_mask_converter.py
│       └── test/
│           └── test_converter.py
├── data/                          # 数据目录
│   ├── input/                     # 原始输入文件（内网敏感数据，不对外）
│   └── desensitized/              # 脱敏后的文件（用于外网 Agent 处理）
├── output/                        # 输出数据目录
│   └── json/                      # 转换后的 JSON 文件
├── scripts/                       # 工具脚本
│   └── desensitize.py             # 数据脱敏脚本
├── tests/                         # 测试目录
├── docs/                          # 文档目录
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

5. **路由Agent智能分析格式**
   ```bash
   # Agent自动识别文件格式并选择专用处理Agent
   python -m log_parser_agent.cli data/desensitized/test_mask.rpt -v
   ```
   路由Agent会：
   - 分析文件格式（表格/键值对/描述性）
   - 选择最合适的专用Agent（TabularAgent/KVAgent/DescriptionAgent）
   - 使用针对性优化的代码生成策略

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
                              │ 4. 路由Agent格式识别
                              │    (表格/KV/描述性)
                              │
                              ▼
                              │ 5. 专用Agent处理
                              │    TabularAgent/KVAgent/
                              │    DescriptionAgent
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
| `-v, --verbose` | 标志 | 否 | 启用详细输出 |

### 使用方式

**方式1：作为 Python 模块运行（推荐）**

```bash
# 基本用法（自动确定输出路径）
# 注意：使用脱敏后的文件，位于 data/desensitized/ 目录
python -m log_parser_agent.cli data/desensitized/test_mask.rpt

# 指定输出路径
python -m log_parser_agent.cli data/desensitized/test_mask.rpt -o converters/custom/converter.py

# 启用详细输出和记忆系统
python -m log_parser_agent.cli data/desensitized/test_mask.rpt -v --memory-file .memory/test_mask.json

# 指定自定义配置文件
python -m log_parser_agent.cli data/desensitized/test_mask.rpt --config config/custom_llm_config.toml
```

**方式2：使用命令行工具（如果已安装且 PATH 配置正确）**

```bash
# 基本用法（注意：使用脱敏后的文件）
log-parser-agent data/desensitized/test_mask.rpt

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

# 2. 生成转换器（外网）- 路由Agent会自动识别格式并选择专用Agent
python -m log_parser_agent.cli data/desensitized/test_mask.rpt -v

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

## 工作流程

1. **路由阶段**: 路由 Agent 分析文件格式，智能识别文件属于表格、键值对还是描述性格式，选择对应的专用处理 Agent
2. **分析阶段**: 分析 Agent 读取输入文件，检测文件结构、分隔符、数据模式等
3. **代码生成阶段**: 根据路由结果使用相应的专用代码生成 Agent：
   - 表格 Agent：针对表格格式优化代码生成
   - KV Agent：针对键值对格式优化代码生成
   - 描述 Agent：针对描述性文本优化代码生成
4. **验证阶段**: 验证 Agent 检查代码语法和逻辑
5. **最终化阶段**: 保存生成的代码到指定路径

如果验证失败，系统会自动重新生成代码（最多重试2次）。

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
- **路由 Agent 架构**:
  - **路由 Agent**: 智能识别文件格式（表格、键值对、描述性），选择最合适的专用处理 Agent
  - **分析 Agent**: 分析日志文件结构、检测模式
  - **专用代码生成 Agent**:
    - **表格 Agent**: 专门处理表格格式文件（如 `.rpt` 文件中的表格数据）
    - **KV Agent**: 专门处理键值对格式文件
    - **描述 Agent**: 专门处理描述性文本文件
  - **验证 Agent**: 验证生成代码的语法和逻辑
- **LLM**: chrisapi 提供商，gpt-5 模型
- **记忆系统**: 追踪对话历史和相似日志格式的成功模式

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
- **Prompts 模块**: 针对不同格式的专用 prompt 配置
- **工作流**: LangGraph 状态机编排整个流程

### 扩展新的文件格式

1. 在 `core/agents/` 中创建新的专用 Agent 类
2. 在 `core/prompts/` 中添加对应的 prompt 配置
3. 在 `RouterAgent` 中添加新的格式检测逻辑
4. 更新 `workflow.py` 中的路由逻辑
5. 更新相关文档

如需扩展功能，可以在相应模块中添加新的工具或 Agent。

## 注意事项

1. 系统需要访问 chrisapi LLM 服务
2. 生成的代码针对特定的日志格式优化，可能需要根据实际情况调整
3. 记忆系统可以存储成功模式，提高后续生成代码的质量

## 测试 LLM 连接

```bash
python -c "from log_parser_agent.core.llm_client import test_llm_connection; test_llm_connection()"
```


python converters/final.py data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt output/json/FQGINE_DidnSidn_VofnChens_39540294_493204.json

