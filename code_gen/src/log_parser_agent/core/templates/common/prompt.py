# 数据转换核心规则 - 所有Agent必须遵循
ORDER_PRESERVATION_RULE = """
=== 数据转换核心规则 ===
1. 必须按照原文件的顺序依次生成JSON，不要漏掉任何内容
2. 保持原始文件的所有信息完整性，不得遗漏任何数据
3. 不要改变内容的逻辑顺序和排列，确保数据的一致性
4. 确保数据的可追溯性，便于对比原始文件和转换结果
"""

DATA_QUALITY_RULES = """
=== 数据质量要求 ===
1. 完整性：不遗漏任何原始数据，保持100%信息保留
2. 准确性：正确解析和转换数据类型，不得错误解释数据
3. 一致性：保持原始数据的逻辑关系和层次结构
4. 可验证性：转换结果应便于验证和追溯原始来源
5. 顺序保持：严格按照原始文件的内容顺序进行转换
"""

# 输出格式规范
OUTPUT_FORMAT_REQUIREMENTS = """
=== 输出格式规范 ===
生成的Python代码必须按照以下JSON结构输出数据：

1. 输出要求：
   - 代码执行后必须将完整的JSON结果同时输出到stdout（用于验证）和文件
   - 使用print(json.dumps(result, ensure_ascii=False, indent=2))输出到控制台
   - 使用json.dump()保存到文件

2. 单个数据块格式（Agent专用）：
   - KeyValues: {{\\"blockType\\": \\"KeyValues\\", \\"title\\": \\"...\\", \\"data\\": {{...}}}}
   - Table: {{\\"blockType\\": \\"Table\\", \\"title\\": \\"...\\", \\"headers\\": [...], \\"rows\\": [...]}}
   - DescriptiveText: {{\\"blockType\\": \\"DescriptiveText\\", \\"text\\": \\"...\\"}}

3. 完整文档格式（主Agent组合）：
   {{
     \\"fileName\\": \\"原始文件名\\",
     \\"header\\": {{...}},  // 文档头部信息
     \\"sections\\": [
       {{
         \\"sectionTitle\\": \\"区块标题\\",
         \\"blocks\\": [
           // 按顺序排列的数据块（KeyValues/Table/DescriptiveText）
         ]
       }}
     ]
   }}

4. 数据块顺序要求：
   - 严格按照原始文件内容的顺序生成数据块
   - 每个数据块代表文件中一个完整的信息单元
   - blocks数组中的顺序反映原始文件的数据排列顺序
"""

# 便捷函数，用于在Agent prompt中引用
def get_core_conversion_rules():
    """获取核心转换规则的完整文本"""
    return ORDER_PRESERVATION_RULE + "\n" + DATA_QUALITY_RULES

def get_order_rule():
    """获取顺序保持规则"""
    return ORDER_PRESERVATION_RULE

def get_quality_rules():
    """获取质量要求规则"""
    return DATA_QUALITY_RULES

def get_output_format_requirements():
    """获取输出格式规范"""
    return OUTPUT_FORMAT_REQUIREMENTS