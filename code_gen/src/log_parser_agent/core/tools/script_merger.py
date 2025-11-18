"""
脚本合并工具：合并多个脚本为统一脚本
"""
import re
import ast
import json
from typing import Dict, List, Any, Set, Tuple
from pathlib import Path


def merge_scripts(script_paths: Dict[str, str], split_block_script_path: str) -> str:
    """
    合并多个脚本为统一脚本
    
    Args:
        script_paths: 脚本路径字典 {blockType: script_path}
        split_block_script_path: split_block函数脚本路径
        
    Returns:
        合并后的脚本代码
    """
    # 读取split_block函数代码
    with open(split_block_script_path, "r", encoding="utf-8") as f:
        split_block_code = f.read()
    
    # 读取所有脚本
    scripts_content = {}
    for block_type, script_path in script_paths.items():
        with open(script_path, "r", encoding="utf-8") as f:
            scripts_content[block_type] = f.read()
    
    # 提取公共函数和块特定函数
    common_functions = _extract_common_functions(scripts_content)
    block_functions = _extract_block_functions(scripts_content, [])  # 不再需要blocks参数
    
    # 生成合并脚本
    merged_code = _generate_merged_script(
        common_functions,
        block_functions,
        scripts_content,
        split_block_code
    )
    
    return merged_code


def _extract_common_functions(scripts_content: Dict[str, str]) -> Dict[str, str]:
    """
    提取公共函数（在所有脚本中都出现的函数）
    
    Args:
        scripts_content: 脚本内容字典 {blockType: content}
        
    Returns:
        公共函数字典 {function_name: function_code}
    """
    if not scripts_content:
        return {}
    
    # 获取所有脚本中的函数
    all_functions = {}
    for block_type, content in scripts_content.items():
        functions = _parse_functions(content)
        for func_name, func_code in functions.items():
            if func_name not in all_functions:
                all_functions[func_name] = []
            all_functions[func_name].append((block_type, func_code))
    
    # 找出在所有脚本中都出现的函数（公共函数）
    common_functions = {}
    for func_name, occurrences in all_functions.items():
        if len(occurrences) == len(scripts_content):
            # 在所有脚本中都出现，选择第一个版本
            common_functions[func_name] = occurrences[0][1]
    
    return common_functions


def _extract_block_functions(scripts_content: Dict[str, str], blocks: List[Dict[str, Any]]) -> Dict[str, Dict[str, str]]:
    """
    提取块特定函数
    
    Args:
        scripts_content: 脚本内容字典
        blocks: 块列表
        
    Returns:
        块函数字典 {blockType: {function_name: function_code}}
    """
    block_functions = {}
    
    for block_type, content in scripts_content.items():
        functions = _parse_functions(content)
        # 移除公共函数
        common_funcs = _extract_common_functions(scripts_content)
        block_specific = {
            name: code for name, code in functions.items()
            if name not in common_funcs
        }
        block_functions[block_type] = block_specific
    
    return block_functions


def _parse_functions(code: str) -> Dict[str, str]:
    """
    解析代码中的函数定义
    
    Args:
        code: Python代码
        
    Returns:
        函数字典 {function_name: function_code}
    """
    functions = {}
    
    try:
        tree = ast.parse(code)
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                # 提取函数代码
                func_code = ast.get_source_segment(code, node)
                if func_code:
                    functions[node.name] = func_code
    except Exception:
        # 如果AST解析失败，使用正则表达式
        pattern = re.compile(r'^def\s+(\w+)\s*\([^)]*\):.*?(?=^def\s|\Z)', re.MULTILINE | re.DOTALL)
        for match in pattern.finditer(code):
            func_name = match.group(1)
            func_code = match.group(0)
            functions[func_name] = func_code
    
    return functions


def _generate_merged_script(
    common_functions: Dict[str, str],
    block_functions: Dict[str, Dict[str, str]],
    scripts_content: Dict[str, str],
    split_block_code: str
) -> str:
    """
    生成合并后的脚本
    
    Args:
        common_functions: 公共函数字典
        block_functions: 块特定函数字典
        scripts_content: 原始脚本内容（用于提取imports等）
        split_block_code: split_block函数代码
        
    Returns:
        合并后的脚本代码
    """
    # 提取imports
    imports = _extract_imports(scripts_content)
    
    # 生成合并脚本
    merged_code = f'''"""
日志文件转 JSON 转换器（合并脚本）
自动生成：基于块拆分和合并
适用于同一类文件格式的所有文件
"""
{imports}

# ========== 公共函数 ==========
'''
    
    # 添加公共函数（如果有）
    if common_functions:
        for func_name, func_code in common_functions.items():
            merged_code += f"{func_code}\n\n"
    else:
        merged_code += "# 无公共函数\n\n"
    
    merged_code += "# ========== 块处理函数 ==========\n"
    
    # 添加块特定函数
    for block_type, functions in block_functions.items():
        if functions:
            merged_code += f"\n# {block_type} 块处理函数\n"
            for func_name, func_code in functions.items():
                merged_code += f"{func_code}\n\n"
    
    # 添加split_block函数
    merged_code += "# ========== 块拆分函数 ==========\n\n"
    merged_code += split_block_code
    merged_code += "\n\n"
    
    # 生成主转换函数（不再需要blocks_config和blocks_json_path）
    merged_code += _generate_main_converter()
    
    return merged_code


def _extract_imports(scripts_content: Dict[str, str]) -> str:
    """
    提取所有脚本中的import语句
    
    Args:
        scripts_content: 脚本内容字典
        
    Returns:
        合并后的import语句
    """
    all_imports = set()
    
    for content in scripts_content.values():
        lines = content.split('\n')
        for line in lines:
            stripped = line.strip()
            if stripped.startswith(('import ', 'from ')):
                all_imports.add(stripped)
    
    return '\n'.join(sorted(all_imports))


def _generate_main_converter() -> str:
    """
    生成主转换函数
    
    Returns:
        主转换函数代码
    """
    # 生成主函数
    main_code = f'''def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON
    根据块配置处理不同格式的块
    
    该函数适用于同一类文件格式的所有文件，通过split_block函数动态识别块。
    
    Args:
        input_path: 输入文件路径
        output_path: 输出 JSON 文件路径
    """
    import json
    import logging
    import os
    from pathlib import Path
    
    # 调用split_block函数动态生成块配置
    blocks_config = split_block(input_path)
    
    # 读取文件内容
    with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
        all_lines = f.readlines()
    
    # 初始化结果结构（符合templates/common/output.json格式）
    result = {{
        "fileName": Path(input_path).name,
        "header": None,
        "sections": [],
    }}
    
    # 按块处理
    block_results = {{}}
    sections_map = {{}}  # section_id -> section数据
    
    for block_config in blocks_config:
        block_id = block_config["id"]
        start_line = block_config["start_line"]
        end_line = block_config["end_line"]
        block_type = block_config["block_type"]
        section_id = block_config.get("section_id", 1)
        
        # 从文件中提取块内容（1-based到0-based转换）
        block_content_lines = all_lines[start_line - 1:end_line]
        block_content = "\\n".join(line.rstrip("\\n\\r") for line in block_content_lines)
        
        if not block_content.strip():
            logging.warning(f"块 {{block_id}} 的content为空，跳过")
            continue
        
        # 调用对应的处理函数（每个类型一个函数）
        try:
            block_result = None
            handler_func_name = block_config["handler_func"]
            
            # 从globals获取函数（函数已在前面定义）
            handler_func = globals().get(handler_func_name)
            
            if handler_func and callable(handler_func):
                # 直接传递content
                block_result = handler_func(block_content)
            else:
                logging.warning(f"未找到处理函数 {{handler_func_name}}")
                continue
            
            # **关键检查**：如果block_result为None，或者对于Table类型，如果headers为空，跳过此块
            if not block_result:
                logging.info(f"跳过块 {{block_id}}（处理函数返回None）")
                continue
            
            # 对于Table类型，检查headers是否为空
            if block_result.get("blockType") == "Table":
                headers = block_result.get("headers", [])
                if not headers:
                    logging.info(f"跳过块 {{block_id}}（Table类型但headers为空）")
                    continue
            
            block_result["id"] = block_id
            block_results[block_id] = block_result
            
            # 构建section信息
            if section_id not in sections_map:
                sections_map[section_id] = {{
                    "id": section_id,  # section ID（全局唯一，从1开始递增）
                    "sectionTitle": "",  # split_block函数中section_title信息未保留，设为空
                    "blocks": [],
                }}
            
            sections_map[section_id]["blocks"].append(block_result)
        
        except Exception as e:
            logging.error(f"处理块 {{block_id}} 时出错: {{e}}")
            continue
    
    # 构建最终结果
    # 第一个KeyValues块作为header
    for block_id in sorted(block_results.keys()):
        block_result = block_results[block_id]
        if block_result.get("blockType") == "KeyValues" and result["header"] is None:
            result["header"] = {{
                "blockType": "KeyValues",
                "title": "Report Header",
                "data": block_result.get("data", {{}}),
            }}
            # 从sections中移除这个块
            for section in sections_map.values():
                section["blocks"] = [b for b in section["blocks"] if b.get("id") != block_id]
            break
    
    # 添加sections（按section_id排序，section_id从1开始）
    for section_id in sorted(sections_map.keys()):
        result["sections"].append(sections_map[section_id])
    
    # 输出到stdout和文件
    try:
        json_output = json.dumps(result, ensure_ascii=False, indent=2)
        print(json_output)
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        
        logging.info(f"成功转换到 {{output_path}}")
    except Exception as e:
        logging.error(f"写入 JSON 文件时出错: {{e}}")
        raise


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="将日志文件转换为 JSON 格式",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("input", help="输入日志文件路径")
    parser.add_argument("output", help="输出 JSON 文件路径")
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="启用详细输出",
    )
    
    args = parser.parse_args()
    
    if args.verbose:
        import logging
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        convert_to_json(args.input, args.output)
        print(f"转换完成: {{args.input}} -> {{args.output}}")
    except Exception as e:
        import logging
        logging.error(f"转换失败: {{e}}")
        import sys
        sys.exit(1)


if __name__ == "__main__":
    import logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    main()
'''
    
    return main_code

