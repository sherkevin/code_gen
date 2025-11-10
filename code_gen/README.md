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

- **`data/input/`** - 原始输入文件目录
  - 存放来自内网的原始日志文件（包含敏感信息）
  - 这些文件不应直接用于外网 Agent 处理
  - 典型文件类型：`.rpt`, `.text` 等

- **`data/desensitized/`** - 脱敏文件目录
  - 存放经过脱敏处理的日志文件
  - 这些文件可以安全地用于外网 Agent 分析
  - 使用 `scripts/desensitize.py` 生成

## 完整工作流程

### 方式一：批量处理（推荐）

使用批量处理脚本，一键完成从脚本生成到文件转换的整个流程：

```bash
# 批量处理指定文件夹下的所有文件（生成脚本并转换）
python scripts/batch_process.py /path/to/input/files

# 处理项目内的脱敏文件目录
python scripts/batch_process.py data/desensitized

# 仅生成转换脚本，不执行转换
python scripts/batch_process.py data/desensitized --skip-parsing

# 仅执行转换，不生成脚本（使用已有脚本）
python scripts/batch_process.py data/desensitized --skip-generation

# 启用详细输出
python scripts/batch_process.py data/desensitized -v
```

**批量处理说明：**
- 原文件名、脚本名、输出文件名保持一致（使用文件名不含扩展名）
- 转换脚本路径：`converters/by_name/{filename}/{filename}_converter.py`
- 输出 JSON 路径：`output/json/{filename}.json`

### 方式二：单文件处理

#### 步骤1：准备脱敏数据

将原始文件放到 `data/input/` 目录，然后使用脱敏工具处理：

```bash
# 脱敏单个文件
python scripts/desensitize.py data/input/test_mask.rpt data/desensitized/test_mask.rpt

# 或批量处理
for file in data/input/*.rpt; do
    python scripts/desensitize.py "$file" "data/desensitized/$(basename $file)"
done
```

#### 步骤2：使用 Agent 生成转换器

使用脱敏后的文件生成转换器代码：

```bash
# 使用脱敏后的文件生成转换器
python -m log_parser_agent.cli data/desensitized/test_mask.rpt
```

<<<<<<< Current (Your changes)
<<<<<<< Current (Your changes)
<<<<<<< Current (Your changes)
<<<<<<< Current (Your changes)
<<<<<<< Current (Your changes)
```bash
# 使用脱敏后的文件生成转换器
python -m src.log_parser_agent.cli data/desensitized/FQCJFS_JifdDiend_34256383_473292.rpt
```
### 步骤3：使用生成的转换器（在内网）
=======
#### 步骤3：使用生成的转换器（在内网）
>>>>>>> Incoming (Background Agent changes)
=======
#### 步骤3：使用生成的转换器（在内网）
>>>>>>> Incoming (Background Agent changes)
=======
#### 步骤3：使用生成的转换器（在内网）
>>>>>>> Incoming (Background Agent changes)
=======
#### 步骤3：使用生成的转换器（在内网）
>>>>>>> Incoming (Background Agent changes)
=======
#### 步骤3：使用生成的转换器（在内网）
>>>>>>> Incoming (Background Agent changes)

将生成的转换器代码传回内网，处理原始文件：

```bash
# 在内网环境中，使用生成的转换器处理原始文件
python converters/by_name/test_mask/test_mask_converter.py data/input/test_mask.rpt output/json/test_mask.json
```

## 使用方法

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
```

**方式2：使用命令行工具（如果已安装且 PATH 配置正确）**

```bash
# 基本用法（注意：使用脱敏后的文件）
log-parser-agent data/desensitized/test_mask.rpt

# 指定输出路径
log-parser-agent data/desensitized/test_mask.rpt -o converters/custom/converter.py
```

> **注意**：如果 `log-parser-agent` 命令不可用，可以：
> - 使用方式1（推荐，更可靠）
> - 执行 `hash -r` 重新加载命令缓存
> - 重新打开终端窗口
> - 确保 `~/.local/bin` 已添加到 PATH 环境变量中

### 使用生成的代码

生成的转换器代码位于 `converters/by_name/{filename}/` 目录下。

> **重要**：
> - 生成的转换器应该在内网环境中使用，处理原始文件（`data/input/`），而不是脱敏文件
> - 如果多次生成同一文件的转换器，会使用版本号区分（`_v0`, `_v1`...），请使用最新版本

```bash
# 在内网环境：使用生成的转换器处理原始文件
# 注意：如果生成了多个版本，请使用最新版本号（如 _v1, _v2）
python converters/by_name/test_mask/test_mask_converter.py data/input/test_mask.rpt output/json/test_mask.json
# 或使用带版本号的文件名：
python converters/by_name/test_mask/test_mask_converter_v1.py data/input/test_mask.rpt output/json/test_mask.json
```

```bash
# 外网环境
python converters/by_name/test_mask/test_mask_converter.py data/desensitized/test_mask.rpt output/json/test_mask.json
```

## 工作流程

1. **分析阶段**: 分析 Agent 读取输入文件，检测文件结构、分隔符、数据模式等
2. **代码生成阶段**: 代码生成 Agent 基于分析结果生成完整的 Python 转换脚本
3. **验证阶段**: 验证 Agent 检查代码语法和逻辑
4. **最终化阶段**: 保存生成的代码到指定路径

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
- **多 Agent 架构**:
  - **分析 Agent**: 分析日志文件结构、检测模式
  - **代码生成 Agent**: 基于分析结果生成完整 Python 脚本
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

## 开发

系统采用模块化设计，各个组件相对独立：

- **工具模块**: 提供基础功能（文件分析、模式检测等）
- **Agent 模块**: 使用 LLM 进行智能分析和生成
- **工作流**: LangGraph 状态机编排整个流程

如需扩展功能，可以在相应模块中添加新的工具或 Agent。

## 注意事项

1. 系统需要访问 chrisapi LLM 服务
2. 生成的代码针对特定的日志格式优化，可能需要根据实际情况调整
3. 记忆系统可以存储成功模式，提高后续生成代码的质量

## 测试 LLM 连接

```bash
python -c "from log_parser_agent.core.llm_client import test_llm_connection; test_llm_connection()"
```

