#!/usr/bin/env python3
"""
批量处理脚本：为指定文件夹下的所有文件生成解析代码并执行解析

功能：
1. 接受一个文件夹路径作为输入
2. 对文件夹下的所有文件生成转换脚本
3. 可以连带运行转换脚本，将原文件转换为 JSON
4. 原文件名、脚本名、输出文件名保持一致
"""
import os
import sys
import subprocess
from pathlib import Path
from typing import List, Tuple, Optional

# 确保输出立即刷新
sys.stdout.reconfigure(line_buffering=True)
sys.stderr.reconfigure(line_buffering=True)


def get_files_from_directory(directory: Path) -> List[Path]:
    """
    获取指定目录下的所有文件
    
    Args:
        directory: 目录路径
        
    Returns:
        文件列表
    """
    if not directory.exists():
        print(f"错误: 目录不存在: {directory}")
        sys.exit(1)
    
    if not directory.is_dir():
        print(f"错误: 路径不是目录: {directory}")
        sys.exit(1)
    
    files = []
    for file_path in directory.iterdir():
        if file_path.is_file():
            files.append(file_path)
    
    return sorted(files)


def get_converter_path(file_stem: str, project_root: Path) -> Optional[Path]:
    """
    获取转换器路径（可能包含版本号）
    
    Args:
        file_stem: 文件名（不含扩展名）
        project_root: 项目根目录
        
    Returns:
        转换器路径，如果不存在则返回 None
    """
    converter_dir = project_root / "converters" / "by_name" / file_stem
    converter_path = converter_dir / f"{file_stem}_converter.py"
    
    # 检查是否有版本号
    if not converter_path.exists():
        # 查找最新版本
        versioned_files = list(converter_dir.glob(f"{file_stem}_converter_v*.py"))
        if versioned_files:
            # 按版本号排序，取最新的
            versioned_files.sort(key=lambda x: int(x.stem.split("_v")[-1]) if "_v" in x.stem else -1)
            converter_path = versioned_files[-1]
    
    return converter_path if converter_path.exists() else None


def generate_converter(input_file: Path, project_root: Path, verbose: bool = False) -> Tuple[bool, Optional[Path]]:
    """
    为输入文件生成转换器代码
    
    Args:
        input_file: 输入文件路径
        project_root: 项目根目录
        verbose: 是否启用详细输出
        
    Returns:
        (是否成功, 转换器路径)
    """
    print(f"\n{'='*60}")
    print(f"正在为文件生成转换器: {input_file.name}")
    print(f"{'='*60}")
    
    # 添加 src 目录到 Python 路径
    src_dir = project_root / "src"
    
    if not src_dir.exists():
        print(f"错误: src 目录不存在: {src_dir}")
        return False, None
    
    # 构建命令，设置 PYTHONPATH
    env = os.environ.copy()
    pythonpath = env.get("PYTHONPATH", "")
    if pythonpath:
        env["PYTHONPATH"] = f"{src_dir}{os.pathsep}{pythonpath}"
    else:
        env["PYTHONPATH"] = str(src_dir)
    
    # 使用绝对路径
    input_file_abs = input_file.resolve() if not input_file.is_absolute() else input_file
    
    cmd = [
        sys.executable,
        "-m",
        "log_parser_agent.cli",
        str(input_file_abs),
    ]
    
    if verbose:
        cmd.append("-v")
    
    if verbose:
        print(f"执行命令: {' '.join(cmd)}")
        print(f"PYTHONPATH: {env.get('PYTHONPATH')}")
        sys.stdout.flush()
    
    try:
        # 实时显示输出，不捕获
        # 增加超时时间：代码生成可能需要较长时间（LLM调用、验证、可能的重试）
        result = subprocess.run(
            cmd,
            cwd=str(project_root),
            env=env,
            timeout=600,  # 增加到10分钟，因为代码生成+验证+可能的重试需要较长时间
        )
        
        if result.returncode == 0:
            # 从输出中提取转换器路径
            # 转换器路径格式: converters/by_name/{filename}/{filename}_converter.py
            file_stem = input_file.stem
            converter_path = get_converter_path(file_stem, project_root)
            
            if converter_path:
                print(f"\n✓ 转换器生成成功: {converter_path.relative_to(project_root)}")
                return True, converter_path
            else:
                print(f"\n⚠ 转换器生成可能失败，文件不存在")
                return False, None
        else:
            print(f"\n✗ 转换器生成失败 (返回码: {result.returncode})")
            return False, None
            
    except subprocess.TimeoutExpired:
        print(f"\n✗ 生成转换器超时（超过10分钟）")
        return False, None
    except Exception as e:
        print(f"\n✗ 生成转换器时出错: {e}")
        return False, None


def run_converter(converter_path: Path, input_file: Path, output_file: Path, project_root: Path, verbose: bool = False) -> bool:
    """
    使用转换器解析文件
    
    Args:
        converter_path: 转换器脚本路径
        input_file: 输入文件路径
        output_file: 输出 JSON 文件路径
        project_root: 项目根目录
        verbose: 是否启用详细输出
        
    Returns:
        是否成功
    """
    print(f"\n{'='*60}")
    print(f"正在使用转换器解析文件: {input_file.name}")
    print(f"输入文件: {input_file}")
    print(f"输出文件: {output_file}")
    print(f"{'='*60}")
    
    # 确保输出目录存在
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    # 构建命令（使用绝对路径）
    converter_abs = converter_path.resolve() if not converter_path.is_absolute() else converter_path
    input_abs = input_file.resolve() if not input_file.is_absolute() else input_file
    output_abs = output_file.resolve() if not output_file.is_absolute() else output_file
    
    cmd = [
        sys.executable,
        str(converter_abs),
        str(input_abs),
        str(output_abs),
    ]
    
    if verbose:
        cmd.append("-v")
    
    if verbose:
        print(f"执行命令: {' '.join(cmd)}")
        sys.stdout.flush()
    
    try:
        # 实时显示输出，不捕获
        result = subprocess.run(
            cmd,
            cwd=str(project_root),
        )
        
        if result.returncode == 0:
            print(f"\n✓ 解析成功: {output_file.relative_to(project_root)}")
            return True
        else:
            print(f"\n✗ 解析失败 (返回码: {result.returncode})")
            return False
            
    except Exception as e:
        print(f"\n✗ 解析时出错: {e}")
        return False


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="批量处理指定文件夹下的所有文件，生成转换脚本并执行转换",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 处理指定文件夹下的所有文件（生成脚本并转换）
  %(prog)s /path/to/input/files
  
  # 仅生成转换脚本，不执行转换
  %(prog)s /path/to/input/files --skip-parsing
  
  # 仅执行转换，不生成脚本（使用已有脚本）
  %(prog)s /path/to/input/files --skip-generation
  
  # 启用详细输出
  %(prog)s /path/to/input/files -v

说明:
  - 原文件名、脚本名、输出文件名保持一致（使用文件名不含扩展名）
  - 转换脚本路径: converters/by_name/{filename}/{filename}_converter.py
  - 输出 JSON 路径: output/json/{filename}.json
        """,
    )
    parser.add_argument(
        "input_dir",
        help="待处理文件的文件夹路径",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="启用详细输出",
    )
    parser.add_argument(
        "--skip-generation",
        action="store_true",
        help="跳过代码生成步骤（仅执行解析）",
    )
    parser.add_argument(
        "--skip-parsing",
        action="store_true",
        help="跳过解析步骤（仅生成代码）",
    )
    
    args = parser.parse_args()
    
    # 切换到项目根目录
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    os.chdir(project_root)
    
    print(f"项目根目录: {project_root}")
    sys.stdout.flush()
    
    # 解析输入目录路径
    input_dir = Path(args.input_dir)
    if not input_dir.is_absolute():
        # 如果是相对路径，相对于项目根目录
        input_dir = project_root / input_dir
    
    # 获取所有文件
    files = get_files_from_directory(input_dir)
    
    if not files:
        print(f"未找到需要处理的文件（目录: {input_dir}）")
        return
    
    print(f"\n找到 {len(files)} 个文件需要处理:")
    for f in files:
        print(f"  - {f.name}")
    
    # 统计信息
    success_generation = 0
    success_parsing = 0
    failed_files = []
    
    # 处理每个文件
    for input_file in files:
        file_stem = input_file.stem  # 文件名（不含扩展名）
        converter_path = None
        
        # 步骤1: 生成转换器代码
        if not args.skip_generation:
            success, converter_path = generate_converter(input_file, project_root, args.verbose)
            if success and converter_path:
                success_generation += 1
            else:
                failed_files.append((input_file.name, "代码生成失败"))
                continue
        else:
            # 如果跳过生成，尝试查找现有的转换器
            converter_path = get_converter_path(file_stem, project_root)
            
            if not converter_path:
                print(f"⚠ 未找到转换器，跳过文件 {input_file.name}")
                failed_files.append((input_file.name, "未找到转换器"))
                continue
        
        # 步骤2: 使用转换器解析文件
        if not args.skip_parsing and converter_path:
            # 输出文件名与原文件名保持一致（不含扩展名）
            output_file = project_root / "output" / "json" / f"{file_stem}.json"
            success = run_converter(converter_path, input_file, output_file, project_root, args.verbose)
            if success:
                success_parsing += 1
            else:
                failed_files.append((input_file.name, "解析失败"))
    
    # 输出统计信息
    print(f"\n{'='*60}")
    print("处理完成统计")
    print(f"{'='*60}")
    if not args.skip_generation:
        print(f"代码生成成功: {success_generation}/{len(files)}")
    if not args.skip_parsing:
        print(f"文件解析成功: {success_parsing}/{len(files)}")
    
    if failed_files:
        print(f"\n失败的文件:")
        for file_name, reason in failed_files:
            print(f"  - {file_name}: {reason}")
    else:
        print("\n✓ 所有文件处理成功！")


if __name__ == "__main__":
    main()

