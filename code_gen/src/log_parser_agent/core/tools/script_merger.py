"""
脚本合并工具：合并多个脚本为统一脚本
"""
import re
import ast
import json
from typing import Dict, List, Any, Set, Tuple
from pathlib import Path


def merge_scripts(script_paths: Dict[str, str], blocks: List[Dict[str, Any]]) -> str:
    """
    合并多个脚本为统一脚本
    
    Args:
        script_paths: 脚本路径字典 {blockType: script_path}
        blocks: 块列表，包含所有块的元信息
        
    Returns:
        合并后的脚本代码
    """
    # 读取所有脚本
    scripts_content = {}
    for block_type, script_path in script_paths.items():
        with open(script_path, "r", encoding="utf-8") as f:
            scripts_content[block_type] = f.read()
    
    # 提取公共函数和块特定函数
    common_functions = _extract_common_functions(scripts_content)
    block_functions = _extract_block_functions(scripts_content, blocks)
    
    # 生成合并脚本
    merged_code = _generate_merged_script(
        common_functions,
        block_functions,
        blocks,
        scripts_content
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
    blocks: List[Dict[str, Any]],
    scripts_content: Dict[str, str]
) -> str:
    """
    生成合并后的脚本
    
    Args:
        common_functions: 公共函数字典
        block_functions: 块特定函数字典
        blocks: 块列表
        scripts_content: 原始脚本内容（用于提取imports等）
        
    Returns:
        合并后的脚本代码
    """
    # 提取imports
    imports = _extract_imports(scripts_content)
    
    # 构建块配置
    blocks_config = []
    for block in blocks:
        block_id = block.get("id")
        start_line = block.get("start_line")
        end_line = block.get("end_line")
        block_type = block.get("blockType") or "Unknown"
        
        # 为每个块生成处理函数名
        handler_func = f"process_{block_type.lower()}_block_{block_id}"
        
        blocks_config.append({
            "id": block_id,
            "start_line": start_line,
            "end_line": end_line,
            "block_type": block_type,
            "handler_func": handler_func,
        })
    
    # 生成合并脚本
    merged_code = f'''"""
日志文件转 JSON 转换器（合并脚本）
自动生成：基于块拆分和合并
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
    
    # 生成主转换函数
    merged_code += _generate_main_converter(blocks_config, blocks)
    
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


def _generate_main_converter(blocks_config: List[Dict[str, Any]], blocks: List[Dict[str, Any]]) -> str:
    """
    生成主转换函数
    
    Args:
        blocks_config: 块配置列表
        blocks: 块列表（包含section_metadata）
        
    Returns:
        主转换函数代码
    """
    # 按block id排序
    blocks_config.sort(key=lambda x: x["id"])
    blocks.sort(key=lambda x: x.get("id", 0))
    
    # 构建块处理映射
    block_handlers = {}
    for block in blocks:
        block_id = block.get("id")
        block_type = block.get("blockType") or "Unknown"
        handler_func = f"process_{block_type.lower()}_block_{block_id}"
        block_handlers[block_id] = {
            "handler": handler_func,
            "type": block_type,
            "start": block.get("start_line"),
            "end": block.get("end_line"),
        }
    
    # 生成块配置和blocks的字符串表示（只保留必要字段）
    # 使用json.dumps然后替换null为None，确保Python代码有效
    blocks_config_str = json.dumps(blocks_config, indent=4, ensure_ascii=False)
    blocks_config_str = blocks_config_str.replace('null', 'None')  # JSON null -> Python None
    
    # blocks只保留必要的元信息用于section分组
    blocks_meta_simple = []
    for block in blocks:
        blocks_meta_simple.append({
            "id": block.get("id"),
            "blockType": block.get("blockType"),
            "section_metadata": block.get("section_metadata", {}),
        })
    blocks_str = json.dumps(blocks_meta_simple, indent=4, ensure_ascii=False)
    blocks_str = blocks_str.replace('null', 'None')  # JSON null -> Python None
    
    # 生成主函数
    main_code = f'''def convert_to_json(input_path: str, output_path: str) -> None:
    """
    将日志文件转换为 JSON
    根据块配置处理不同格式的块
    
    Args:
        input_path: 输入文件路径
        output_path: 输出 JSON 文件路径
    """
    import json
    import logging
    from pathlib import Path
    
    # 读取文件所有行
    with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
        all_lines = [line.rstrip("\\n\\r") for line in f.readlines()]
    
    # 初始化结果结构（符合templates/common/output.json格式）
    result = {{
        "fileName": Path(input_path).name,
        "header": None,
        "sections": [],
    }}
    
    # 块配置（按id排序）
    blocks_config = {blocks_config_str}
    
    # 块元信息
    blocks_meta = {blocks_str}
    
    # 按块处理
    block_results = {{}}
    sections_map = {{}}  # section_id -> section数据
    
    for block_config in blocks_config:
        block_id = block_config["id"]
        start_line = block_config["start_line"]
        end_line = block_config["end_line"]
        block_type = block_config["block_type"]
        
        # 调用对应的处理函数
        try:
            block_result = None
            # 使用函数名直接调用（函数已在前面定义）
            handler_func_name = block_config["handler_func"]
            
            # 构建函数调用映射（在运行时使用）
            # 由于函数已在前面定义，可以直接通过名称调用
            handler_func = None
            try:
                # 尝试从locals获取
                handler_func = locals().get(handler_func_name)
                if handler_func is None:
                    # 尝试从globals获取
                    handler_func = globals().get(handler_func_name)
            except Exception:
                pass
            
            if handler_func and callable(handler_func):
                block_result = handler_func(all_lines, start_line, end_line)
            else:
                # 如果找不到函数，使用eval（函数名作为字符串）
                try:
                    handler_func = eval(handler_func_name)
                    block_result = handler_func(all_lines, start_line, end_line)
                except (NameError, TypeError) as e:
                    logging.warning(f"未找到处理函数 {{handler_func_name}}: {{e}}")
                    continue
            
            if block_result:
                block_result["id"] = block_id
                block_results[block_id] = block_result
                
                # 获取section信息
                block_meta = next((b for b in blocks_meta if b.get("id") == block_id), None)
                if block_meta:
                    section_meta = block_meta.get("section_metadata", {{}})
                    section_id = section_meta.get("section_id", 1)  # 默认section_id=1（文件开头）
                    
                    if section_id not in sections_map:
                        sections_map[section_id] = {{
                            "id": section_id,  # section ID（全局唯一，从1开始递增）
                            "sectionTitle": section_meta.get("section_title") or "",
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

