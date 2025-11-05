# 完整工作流程指南

## 数据目录分工

### data/input/
- **用途**：存放原始日志文件（内网敏感数据）
- **来源**：从内网系统获取的原始日志文件
- **特点**：包含敏感信息，不应直接用于外网 Agent 处理
- **文件类型**：`.rpt`, `.text`, `.log` 等

### data/desensitized/
- **用途**：存放脱敏后的日志文件
- **来源**：通过 `scripts/desensitize.py` 对原始文件脱敏生成
- **特点**：已去除敏感信息，可安全用于外网 Agent 分析
- **处理**：用于生成转换器代码（Agent 处理）

## 完整工作流程

### 阶段1：数据准备（内网）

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

### 阶段2：生成转换器（外网）

4. **传输脱敏文件到外网**
   - 将 `data/desensitized/` 目录中的文件传输到外网环境

5. **使用 Agent 生成转换器**
   ```bash
   # 在外网环境，使用脱敏文件生成转换器
   python -m log_parser_agent.cli data/desensitized/test_mask.rpt
   ```

   生成的转换器将保存在：`converters/by_name/test_mask/test_mask_converter.py`

6. **传输转换器代码回内网**
   - 将生成的转换器代码传回内网环境

### 阶段3：数据转换（内网）

7. **使用转换器处理原始文件**
   ```bash
   # 在内网环境，使用转换器处理原始文件
   python converters/by_name/test_mask/test_mask_converter.py \
       data/input/test_mask.rpt \
       output/json/test_mask.json
   ```

8. **验证输出结果**
   ```bash
   # 检查生成的 JSON 文件
   cat output/json/test_mask.json | head -20
   ```

## 工作流程图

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
                              │ 4. Agent 分析
                              │
                              ▼
                              converters/by_name/
                              test_mask/
                              test_mask_converter.py
                              │
                              │ 5. 传输回内网
                              │
           ◄──────────────────┘
           │
           │ 6. 使用转换器
           │
           ▼
   output/json/test_mask.json
   (结构化 JSON)
```

## 注意事项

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

## 快速开始示例

```bash
# 1. 准备脱敏文件（内网）
python scripts/desensitize.py data/input/test_mask.rpt data/desensitized/test_mask.rpt

# 2. 生成转换器（外网）
python -m log_parser_agent.cli data/desensitized/test_mask.rpt

# 3. 使用转换器（内网）
python converters/by_name/test_mask/test_mask_converter.py \
    data/input/test_mask.rpt \
    output/json/test_mask.json
```

