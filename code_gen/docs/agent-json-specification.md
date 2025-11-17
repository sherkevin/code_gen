# Agent输入输出JSON格式规范

## 1. 概述

本文档定义了代码生成系统中所有Agent的标准化输入输出JSON格式。这些规范确保Agent间的数据传递类型安全、结构清晰，便于调试和维护。

### 1.1 文档目的

- **类型安全**: 明确每个Agent的输入输出数据结构
- **接口规范**: 统一Agent间的数据交换格式
- **开发指南**: 为开发者提供清晰的API参考
- **调试辅助**: 标准化的JSON格式便于问题排查

### 1.2 适用范围

本文档适用于以下Agent：
- `AnalyzerAgent`: 文件结构分析
- `RouterAgent`: 格式路由决策
- `KVAgent`: 键值对格式代码生成
- `TabularAgent`: 表格格式代码生成
- `DescriptionAgent`: 描述性文本格式代码生成
- `ValidatorAgent`: 代码验证

### 1.3 版本信息

- **版本**: 1.0.0
- **最后更新**: 2025-11-17
- **维护者**: AI Agents Team

## 2. 通用约定

### 2.1 命名规范

- **字段命名**: 使用camelCase（如`filePath`）或snake_case（如`file_path`），实际代码中使用snake_case
- **类型命名**: 使用PascalCase（如`AnalyzerOutput`）
- **枚举值**: 使用小写字母和下划线（如`key_value`, `tabular`）

### 2.2 数据类型

| JSON类型 | Python类型 | 说明 |
|---------|-----------|------|
| `string` | `str` | 字符串 |
| `number` | `int` / `float` | 数字 |
| `boolean` | `bool` | 布尔值 |
| `array` | `List[T]` | 数组 |
| `object` | `Dict[str, Any]` | 对象/字典 |
| `null` | `None` / `Optional[T]` | 空值 |

### 2.3 可选字段

- 可选字段使用`Optional[T]`类型
- 可选字段在JSON中可能不存在，或值为`null`
- 必填字段在文档中标记为`required`

### 2.4 错误处理

所有Agent的输出都应包含错误处理字段：
- `success`: 操作是否成功
- `error_message`: 错误信息（可选）

## 3. AnalyzerAgent JSON规范

### 3.1 输入格式

**接口**: `analyze(file_path: str) -> Dict[str, Any]`

**JSON Schema**:
```json
{
  "file_path": "string (required)"
}
```

**示例** (`examples/analyzer-input.json`):
```json
{
  "file_path": "data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt"
}
```

### 3.2 输出格式

**JSON Schema**:
```json
{
  "file_analysis": {
    "file_path": "string (required)",
    "total_lines": "integer (required)",
    "delimiters": ["string"],
    "patterns": {
      "key_value": [{"key": "string", "value": "string"}],
      "tabular": "boolean",
      "hierarchical": "boolean",
      "sections": [{"line": "integer", "content": "string"}]
    },
    "sample_lines": ["string"],
    "data_types": {
      "dates": ["string"],
      "numbers": ["string"],
      "strings": ["string"]
    },
    "encoding": "string"
  },
  "pattern_info": {
    "pattern_type": "string (key_value|tabular|descriptive|hierarchical|mixed)",
    "key_value_pairs": [{"key": "string", "value": "string"}],
    "tabular_info": "object (optional)",
    "hierarchical_info": "object (optional)",
    "sections": [{"separator_line": "integer", "title": "string", "separator": "string", "content": ["string"]}],
    "metadata": "object"
  },
  "llm_analysis": {
    "analysis": "string (optional)",
    "success": "boolean",
    "error": "string (optional)"
  },
  "summary": "string (optional)",
  "processing_time": "number (optional)",
  "success": "boolean (optional, default: true)",
  "error_message": "string (optional)"
}
```

**字段说明**:

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `file_analysis` | `object` | ✅ | 文件分析结果，包含文件基本信息和模式检测结果 |
| `file_analysis.file_path` | `string` | ✅ | 文件路径 |
| `file_analysis.total_lines` | `integer` | ✅ | 文件总行数 |
| `file_analysis.delimiters` | `array` | ❌ | 检测到的分隔符列表（如`["space", "colon"]`） |
| `file_analysis.patterns` | `object` | ❌ | 模式检测结果 |
| `file_analysis.patterns.key_value` | `array` | ❌ | 键值对样本列表 |
| `file_analysis.patterns.tabular` | `boolean` | ❌ | 是否包含表格数据 |
| `file_analysis.patterns.hierarchical` | `boolean` | ❌ | 是否包含层次结构 |
| `file_analysis.patterns.sections` | `array` | ❌ | 区块信息列表 |
| `file_analysis.sample_lines` | `array` | ❌ | 采样行列表（前100行+中间100行+后50行） |
| `pattern_info` | `object` | ✅ | 模式分析信息 |
| `pattern_info.pattern_type` | `string` | ✅ | 模式类型：`key_value`、`tabular`、`descriptive`、`hierarchical`、`mixed` |
| `pattern_info.key_value_pairs` | `array` | ❌ | 键值对样本（最多10个） |
| `pattern_info.sections` | `array` | ❌ | 区块信息，包含分隔符行号和标题 |
| `llm_analysis` | `object` | ❌ | LLM深度分析结果 |
| `llm_analysis.analysis` | `string` | ❌ | LLM分析内容（JSON字符串或文本） |
| `llm_analysis.success` | `boolean` | ❌ | LLM分析是否成功 |
| `summary` | `string` | ❌ | 分析摘要文本 |
| `success` | `boolean` | ❌ | 分析是否成功（默认：`true`） |
| `error_message` | `string` | ❌ | 错误信息（仅在失败时存在） |

**完整示例** (`examples/analyzer-output.json`):
```json
{
  "file_analysis": {
    "file_path": "data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt",
    "total_lines": 7405,
    "delimiters": ["space"],
    "patterns": {
      "key_value": [
        {"key": "Htalghsi", "value": "HWUM                 Dfkd: 10/26/2025       Jisu: 94:47:02 ~ 07:32:19"},
        {"key": "GwGsupqjz", "value": "UFX"}
      ],
      "tabular": false,
      "hierarchical": false,
      "sections": [
        {"line": 5, "content": "-------------------- Klnm Mncxfdogsf -------------"},
        {"line": 29, "content": "-------- Taariqg Nmacraffn nfj Pdxbf1 R DnqnroRjd "}
      ]
    },
    "sample_lines": [
      "Uwdqhpkdg Rektoupelmc: Tzzba Efgww Lftcni Xktrmecoro",
      "Htalghsi: HWUM                 Dfkd: 10/26/2025       Jisu: 94:47:02 ~ 07:32:19"
    ],
    "encoding": "utf-8"
  },
  "pattern_info": {
    "pattern_type": "key_value",
    "key_value_pairs": [
      {"key": "Htalghsi", "value": "HWUM                 Dfkd: 10/26/2025       Jisu: 94:47:02 ~ 07:32:19"},
      {"key": "GwGsupqjz", "value": "UFX"},
      {"key": "SaUgswl", "value": "UFX"}
    ],
    "sections": [
      {
        "separator_line": 5,
        "title": "Klnm Mncxfdogsf",
        "separator": "-------------------- Klnm Mncxfdogsf --------------------",
        "content": ["Pxorwtf Khpa                      : Rektoupelmc"]
      }
    ],
    "metadata": {}
  },
  "llm_analysis": {
    "analysis": "{\"analysis\": {\"main_structure_features\": {...}}}",
    "success": true
  },
  "summary": "文件包含7405行，主要格式为键值对，检测到多个区块分隔符",
  "success": true
}
```

## 4. RouterAgent JSON规范

### 4.1 输入格式

**接口**: `route(file_path: str, analysis_result: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

**JSON Schema**:
```json
{
  "file_path": "string (required)",
  "analysis_result": "object (optional)"
}
```

**示例** (`examples/router-input.json`):
```json
{
  "file_path": "data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt",
  "analysis_result": {
    "file_analysis": {...},
    "pattern_info": {
      "pattern_type": "key_value"
    }
  }
}
```

### 4.2 输出格式

**JSON Schema**:
```json
{
  "format_type": "string (required, tabular|key_value|description|unknown)",
  "agent_type": "string (required, tabular_agent|kv_agent|description_agent|general_agent)",
  "file_analysis": "object (required)",
  "confidence": "number (required, 0.0-1.0)",
  "based_on_tool": "boolean (optional)",
  "based_on_analysis": "boolean (optional)",
  "processing_time": "number (optional)",
  "success": "boolean (optional, default: true)",
  "error_message": "string (optional)"
}
```

**字段说明**:

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `format_type` | `string` | ✅ | 确定的数据格式：`tabular`、`key_value`、`description`、`unknown` |
| `agent_type` | `string` | ✅ | 推荐的Agent类型：`tabular_agent`、`kv_agent`、`description_agent`、`general_agent` |
| `file_analysis` | `object` | ✅ | 文件分析结果（与AnalyzerAgent输出中的`file_analysis`相同结构） |
| `confidence` | `number` | ✅ | 路由决策置信度（0.0-1.0） |
| `based_on_tool` | `boolean` | ❌ | 是否基于工具检测（确定性方法） |
| `based_on_analysis` | `boolean` | ❌ | 是否基于分析结果 |
| `success` | `boolean` | ❌ | 路由是否成功（默认：`true`） |
| `error_message` | `string` | ❌ | 错误信息 |

**完整示例** (`examples/router-output.json`):
```json
{
  "format_type": "key_value",
  "agent_type": "kv_agent",
  "file_analysis": {
    "file_path": "data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt",
    "total_lines": 7405,
    "delimiters": ["space"]
  },
  "confidence": 0.85,
  "based_on_tool": true,
  "success": true
}
```

## 5. ValidatorAgent JSON规范

### 5.1 输入格式

**接口**: `validate(code: str, test_file_path: Optional[str] = None) -> Dict[str, Any]`

**JSON Schema**:
```json
{
  "code": "string (required)",
  "test_file_path": "string (optional)"
}
```

**示例** (`examples/validator-input.json`):
```json
{
  "code": "import json\n\ndef convert_to_json(input_path, output_path):\n    ...",
  "test_file_path": "data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt"
}
```

### 5.2 输出格式

**JSON Schema**:
```json
{
  "overall_valid": "boolean (required)",
  "syntax_valid": "boolean (required)",
  "execution_success": "boolean (required)",
  "json_valid": "boolean (required)",
  "errors": ["string"],
  "partial_success": "boolean",
  "successful_blocks": ["string"],
  "stdout": "string",
  "stderr": "string",
  "execution_time": "number (optional)",
  "structure_check": "object (optional)",
  "warnings": ["string (optional)"],
  "processing_time": "number (optional)"
}
```

**字段说明**:

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `overall_valid` | `boolean` | ✅ | 总体验证结果（`syntax_valid && execution_success && json_valid`） |
| `syntax_valid` | `boolean` | ✅ | 语法是否有效（通过AST解析检查） |
| `execution_success` | `boolean` | ✅ | 执行是否成功（返回码为0） |
| `json_valid` | `boolean` | ✅ | JSON输出格式是否有效 |
| `errors` | `array` | ✅ | 错误列表（字符串格式） |
| `partial_success` | `boolean` | ❌ | 是否有部分成功（部分代码块成功解析） |
| `successful_blocks` | `array` | ❌ | 成功解析的块类型列表（如`["KeyValues", "Table"]`） |
| `stdout` | `string` | ✅ | 标准输出（代码执行后的stdout） |
| `stderr` | `string` | ✅ | 标准错误（代码执行后的stderr） |
| `execution_time` | `number` | ❌ | 代码执行时间（秒） |
| `structure_check` | `object` | ❌ | 结构检查结果（包含`has_main`、`has_argparse`等） |
| `warnings` | `array` | ❌ | 警告列表 |

**完整示例** (`examples/validator-output.json`):
```json
{
  "overall_valid": true,
  "syntax_valid": true,
  "execution_success": true,
  "json_valid": true,
  "errors": [],
  "partial_success": false,
  "successful_blocks": ["KeyValues"],
  "stdout": "{\"fileName\": \"test.rpt\", \"header\": {}, \"sections\": [...]}",
  "stderr": "",
  "execution_time": 1.23,
  "structure_check": {
    "has_main": true,
    "has_argparse": true,
    "has_error_handling": true,
    "has_logging": true,
    "has_json_output": true
  },
  "warnings": []
}
```

**错误示例**:
```json
{
  "overall_valid": false,
  "syntax_valid": false,
  "execution_success": false,
  "json_valid": false,
  "errors": [
    "语法错误: invalid syntax (line 45)",
    "File \"temp_code.py\", line 45, in <module>"
  ],
  "partial_success": false,
  "successful_blocks": [],
  "stdout": "",
  "stderr": "SyntaxError: invalid syntax\n  File \"temp_code.py\", line 45\n    if x ==\n            ^\nSyntaxError: invalid syntax"
}
```

## 6. CodeGeneratorAgent JSON规范

### 6.1 输入格式（KVAgent/TabularAgent/DescriptionAgent通用）

**接口**: `generate(analysis_result: Dict[str, Any], validation_errors: Optional[list] = None, previous_code: Optional[str] = None) -> str`

**JSON Schema**:
```json
{
  "analysis_result": {
    "file_analysis": "object (required)",
    "pattern_info": "object (required)"
  },
  "validation_errors": ["string (optional)"],
  "previous_code": "string (optional)"
}
```

**字段说明**:

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `analysis_result` | `object` | ✅ | 分析结果（来自AnalyzerAgent） |
| `analysis_result.file_analysis` | `object` | ✅ | 文件分析结果 |
| `analysis_result.pattern_info` | `object` | ✅ | 模式分析信息 |
| `validation_errors` | `array` | ❌ | 验证错误列表（用于修正模式） |
| `previous_code` | `string` | ❌ | 之前的代码（用于修正模式） |

**首次生成模式示例** (`examples/code-generator-input.json`):
```json
{
  "analysis_result": {
    "file_analysis": {
      "file_path": "data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt",
      "total_lines": 7405,
      "delimiters": ["space"]
    },
    "pattern_info": {
      "pattern_type": "key_value",
      "key_value_pairs": [
        {"key": "Htalghsi", "value": "HWUM                 Dfkd: 10/26/2025"}
      ]
    }
  }
}
```

**修正模式示例**:
```json
{
  "analysis_result": {
    "file_analysis": {...},
    "pattern_info": {...}
  },
  "validation_errors": [
    "语法错误: invalid syntax (line 45)",
    "JSON解析错误: Expecting ',' delimiter"
  ],
  "previous_code": "import json\n\ndef convert_to_json(...):\n    ..."
}
```

### 6.2 输出格式

**输出**: `str` (Python代码字符串，不是JSON)

**代码要求**:
- 必须是完整的、可执行的Python代码
- 包含`main()`函数和`if __name__ == "__main__"`块
- 支持命令行参数（使用`argparse`）
- 包含错误处理和日志记录
- 输出格式必须符合`templates/common/output.json`规范
- 代码执行后必须将JSON结果输出到stdout（用于验证）

**输出格式规范**（代码生成的JSON输出）:
```json
{
  "fileName": "string",
  "header": {
    "blockType": "KeyValues|Table|DescriptiveText",
    "title": "string",
    "data": "object (for KeyValues)",
    "headers": ["string"] (for Table),
    "rows": [{"col1": "value1", ...}] (for Table),
    "text": "string (for DescriptiveText)"
  },
  "sections": [
    {
      "sectionTitle": "string",
      "blocks": [
        {
          "blockType": "KeyValues|Table|DescriptiveText",
          "title": "string",
          "data": "object (for KeyValues)",
          "headers": ["string"] (for Table),
          "rows": [{"col1": "value1", ...}] (for Table),
          "text": "string (for DescriptiveText)"
        }
      ]
    }
  ]
}
```

## 7. 数据流转示例

### 7.1 完整工作流JSON数据流

以下示例展示了一个完整的Agent协作流程中JSON数据的流转：

**步骤1: AnalyzerAgent分析**
```json
// 输入
{
  "file_path": "data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt"
}

// 输出
{
  "file_analysis": {...},
  "pattern_info": {
    "pattern_type": "key_value",
    "key_value_pairs": [...]
  },
  "llm_analysis": {...},
  "summary": "..."
}
```

**步骤2: RouterAgent路由**
```json
// 输入（使用AnalyzerAgent的输出）
{
  "file_path": "data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt",
  "analysis_result": {
    "file_analysis": {...},
    "pattern_info": {
      "pattern_type": "key_value"
    }
  }
}

// 输出
{
  "format_type": "key_value",
  "agent_type": "kv_agent",
  "file_analysis": {...},
  "confidence": 0.85,
  "based_on_tool": true
}
```

**步骤3: KVAgent生成代码**
```json
// 输入（使用AnalyzerAgent的输出）
{
  "analysis_result": {
    "file_analysis": {...},
    "pattern_info": {...}
  }
}

// 输出（Python代码字符串，不是JSON）
"import json\nimport argparse\n\ndef convert_to_json(...):\n    ..."
```

**步骤4: ValidatorAgent验证**
```json
// 输入
{
  "code": "import json\n...",
  "test_file_path": "data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt"
}

// 输出
{
  "overall_valid": true,
  "syntax_valid": true,
  "execution_success": true,
  "json_valid": true,
  "errors": [],
  "successful_blocks": ["KeyValues"]
}
```

**步骤5: 如果验证失败，KVAgent修正代码**
```json
// 输入（修正模式）
{
  "analysis_result": {...},
  "validation_errors": [
    "语法错误: invalid syntax (line 45)"
  ],
  "previous_code": "import json\n..."
}

// 输出（修正后的Python代码）
"import json\n... (修正后的代码)"
```

## 8. 错误处理格式规范

### 8.1 错误码定义

| 错误码 | 说明 | 严重程度 |
|--------|------|----------|
| `SYNTAX_ERROR` | Python语法错误 | `error` |
| `EXECUTION_ERROR` | 代码执行错误 | `error` |
| `JSON_PARSE_ERROR` | JSON解析错误 | `error` |
| `JSON_SCHEMA_ERROR` | JSON格式不符合规范 | `error` |
| `FILE_NOT_FOUND` | 文件未找到 | `error` |
| `PERMISSION_ERROR` | 文件权限错误 | `error` |
| `TIMEOUT_ERROR` | 执行超时 | `error` |
| `PARTIAL_SUCCESS` | 部分成功 | `warning` |
| `VALIDATION_WARNING` | 验证警告 | `warning` |

### 8.2 错误格式

**标准错误格式**:
```json
{
  "error_code": "SYNTAX_ERROR",
  "message": "语法错误: invalid syntax (line 45)",
  "line_number": 45,
  "severity": "error",
  "details": {
    "file": "temp_code.py",
    "column": 10,
    "suggestion": "检查第45行的语法"
  }
}
```

**简化错误格式**（ValidatorAgent实际使用）:
```json
{
  "errors": [
    "语法错误: invalid syntax (line 45)",
    "File \"temp_code.py\", line 45, in <module>"
  ]
}
```

### 8.3 错误处理最佳实践

1. **错误信息清晰**: 包含错误类型、位置和可能的解决方案
2. **错误分级**: 区分`error`和`warning`
3. **部分成功识别**: 即使整体失败，也要识别成功解析的部分
4. **错误恢复**: 提供足够的错误信息以便Agent进行修正

## 9. 版本控制

### 9.1 JSON格式版本

当前版本: **v1.0.0**

### 9.2 版本兼容性

- **向后兼容**: 新版本应保持向后兼容，新增字段应为可选字段
- **版本标识**: 可在JSON根节点添加`version`字段标识格式版本
- **废弃字段**: 废弃字段应保留至少一个版本周期，并标记为`deprecated`

### 9.3 版本升级策略

1. **小版本升级** (1.0.0 -> 1.1.0): 添加可选字段，保持向后兼容
2. **中版本升级** (1.0.0 -> 2.0.0): 修改字段结构，提供迁移指南
3. **大版本升级** (1.0.0 -> 2.0.0): 重大结构变更，需要代码重构

## 10. 参考资源

### 10.1 相关文件

- **类型定义**: `src/log_parser_agent/core/types/agent_types.py`
- **输出模板**: `src/log_parser_agent/core/templates/common/output.json`
- **格式专用模板**: 
  - `src/log_parser_agent/core/templates/agents/kv/output.json`
  - `src/log_parser_agent/core/templates/agents/tabular/output.json`
  - `src/log_parser_agent/core/templates/agents/description/output.json`

### 10.2 示例文件

所有JSON示例文件位于 `docs/examples/` 目录：
- `analyzer-input.json`
- `analyzer-output.json`
- `router-input.json`
- `router-output.json`
- `validator-input.json`
- `validator-output.json`
- `code-generator-input.json`

### 10.3 工具和验证

- **JSON Schema验证**: 可使用JSON Schema验证工具验证JSON格式
- **Pydantic验证**: 类型定义使用Pydantic，支持运行时验证
- **IDE支持**: 类型定义提供完整的IDE智能提示

## 11. 附录

### 11.1 常见问题

**Q: 为什么某些字段使用Dict而不是严格类型？**
A: 为了兼容现有代码的实际返回格式，避免大规模重构。未来版本将逐步迁移到严格类型。

**Q: errors字段为什么是字符串列表而不是对象列表？**
A: ValidatorAgent实际返回的是字符串列表，为了保持兼容性。ValidationError对象类型用于未来扩展。

**Q: 如何验证JSON是否符合规范？**
A: 可以使用Pydantic模型进行验证，或使用JSON Schema验证工具。

### 11.2 更新日志

- **2025-11-17**: 初始版本，定义所有Agent的JSON格式规范


