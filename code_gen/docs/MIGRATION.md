# 项目重构迁移指南

## 概述

项目已从旧的 `scripts/` 目录结构重构为标准 Python 项目结构。

## 目录结构变更

### 旧结构
```
ETL/
├── scripts/
│   ├── log_parser_agent.py
│   ├── llm_client.py
│   ├── agents/
│   ├── tools/
│   └── memory/
└── config/
```

### 新结构
```
ETL/
├── src/
│   └── log_parser_agent/
│       ├── cli.py              # 原 log_parser_agent.py
│       ├── workflow.py         # 工作流定义
│       └── core/
│           ├── llm_client.py
│           ├── agents/
│           ├── tools/
│           └── memory/
├── converters/                 # 新增：生成的转换器
├── data/                      # 新增：数据目录
├── output/                    # 新增：输出目录
└── config/
```

## 使用方式变更

### 旧方式
```bash
python scripts/log_parser_agent.py input.rpt output.py
```

### 新方式（推荐）

**方式1：安装后使用命令行**
```bash
pip install -e .
log-parser-agent input.rpt
```

**方式2：作为模块运行**
```bash
python -m log_parser_agent.cli input.rpt
```

**方式3：直接运行（开发模式）**
```bash
python src/log_parser_agent/cli.py input.rpt
```

## 转换器存储位置变更

### 旧方式
- 用户指定任意输出路径
- 可能散落在项目各处

### 新方式
- **默认**：自动存储在 `converters/by_name/{filename}/{filename}_converter.py`
- **自定义**：使用 `-o` 参数指定路径

## 导入路径变更

### 旧方式
```python
from scripts.llm_client import create_llm
from scripts.agents import AnalyzerAgent
```

### 新方式
```python
from log_parser_agent.core.llm_client import create_llm
from log_parser_agent.core.agents import AnalyzerAgent
```

或使用简化的导入：
```python
from log_parser_agent.core import create_llm, AnalyzerAgent
```

## 配置文件位置

配置文件位置保持不变：`config/llm_config.toml`

## 数据文件组织

建议将数据文件组织到新目录：
- 原始输入文件 → `data/input/`
- 脱敏文件 → `data/desensitized/`
- 输出 JSON → `output/json/`

## 迁移步骤

1. **备份现有文件**（如果需要）

2. **安装新版本**
   ```bash
   pip install -e .
   ```

3. **移动数据文件**（可选）
   ```bash
   mv test_mask.rpt data/desensitized/
   ```

4. **更新脚本引用**
   如果有其他脚本引用旧的路径，需要更新为新的导入路径。

5. **重新生成转换器**
   由于目录结构变更，建议重新生成转换器以确保使用最新的代码结构。

## 兼容性说明

旧的 `scripts/` 目录仍然保留以下文件：
- `scripts/desensitize.py` - 脱敏工具（保持不变）

其他文件已移动到新结构，旧文件可以删除（但建议先确认不再使用）。

## 问题排查

如果遇到导入错误：

1. **确保已安装包**：
   ```bash
   pip install -e .
   ```

2. **检查 Python 路径**：
   ```python
   import sys
   print(sys.path)
   ```

3. **使用绝对导入**：
   确保使用 `from log_parser_agent.core.xxx import yyy` 而不是相对导入。

