#!/usr/bin/env python3
"""
批量处理脚本：为 data/desensitized 目录下的所有文件生成解析代码并执行解析
"""
import os
import sys
import subprocess
from pathlib import Path
from typing import List, Tuple

# 确保输出立即刷新
sys.stdout.reconfigure(line_buffering=True)
sys.stderr.reconfigure(line_buffering=True)


def get_desensitized_files() -> List[Path]:
    """获取 data/desensitized 目录下的所有文件"""
    desensitized_dir = Path("data/desensitized")
    if not desensitized_dir.exists():
        print(f"错误: 目录不存在: {desensitized_dir}")
        sys.exit(1)
    
    files = []
    for file_path in desensitized_dir.iterdir():
        if file_path.is_file():
            files.append(file_path)
    
    return sorted(files)


def generate_converter(input_file: Path, verbose: bool = False) -> Tuple[bool, str]:
    """
    为输入文件生成转换器代码
    
    Args:
        input_file: 输入文件路径
        verbose: 是否启用详细输出
        
    Returns:
        (是否成功, 转换器路径)
    """
    print(f"\n{'='*60}")
    print(f"正在为文件生成转换器: {input_file.name}")
    print(f"{'='*60}")
    
    # 添加 src 目录到 Python 路径
    project_root = Path.cwd()
    src_dir = project_root / "src"
    
    if not src_dir.exists():
        print(f"错误: src 目录不存在: {src_dir}")
        return False, ""
    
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
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=str(project_root),
            env=env,
            timeout=300,  # 5分钟超时
        )
        
        if result.returncode == 0:
            # 从输出中提取转换器路径
            # 转换器路径格式: converters/by_name/{filename}/{filename}_converter.py
            file_stem = input_file.stem
            converter_dir = Path("converters/by_name") / file_stem
            converter_path = converter_dir / f"{file_stem}_converter.py"
            
            # 检查是否有版本号
            if not converter_path.exists():
                # 查找最新版本
                versioned_files = list(converter_dir.glob(f"{file_stem}_converter_v*.py"))
                if versioned_files:
                    # 按版本号排序，取最新的
                    versioned_files.sort(key=lambda x: int(x.stem.split("_v")[-1]) if "_v" in x.stem else -1)
                    converter_path = versioned_files[-1]
            
            if converter_path.exists():
                print(f"✓ 转换器生成成功: {converter_path}")
                return True, str(converter_path)
            else:
                print(f"⚠ 转换器生成可能失败，文件不存在: {converter_path}")
                return False, ""
        else:
            print(f"✗ 转换器生成失败")
            print(f"错误输出: {result.stderr}")
            return False, ""
            
    except Exception as e:
        print(f"✗ 生成转换器时出错: {e}")
        return False, ""


def run_converter(converter_path: str, input_file: Path, output_file: Path, verbose: bool = False) -> bool:
    """
    使用转换器解析文件
    
    Args:
        converter_path: 转换器脚本路径
        input_file: 输入文件路径
        output_file: 输出 JSON 文件路径
        verbose: 是否启用详细输出
        
    Returns:
        是否成功
    """
    print(f"\n{'='*60}")
    print(f"正在使用转换器解析文件: {input_file.name}")
    print(f"{'='*60}")
    
    # 确保输出目录存在
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    # 构建命令
    cmd = [
        sys.executable,
        converter_path,
        str(input_file),
        str(output_file),
    ]
    
    if verbose:
        cmd.append("-v")
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=Path.cwd(),
        )
        
        if result.returncode == 0:
            print(f"✓ 解析成功: {output_file}")
            if verbose and result.stdout:
                print(f"输出: {result.stdout}")
            return True
        else:
            print(f"✗ 解析失败")
            if result.stderr:
                print(f"错误输出: {result.stderr}")
            if result.stdout:
                print(f"标准输出: {result.stdout}")
            return False
            
    except Exception as e:
        print(f"✗ 解析时出错: {e}")
        return False


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="批量处理 data/desensitized 目录下的所有文件",
        formatter_class=argparse.RawDescriptionHelpFormatter,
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
    
    print(f"工作目录: {project_root}")
    sys.stdout.flush()
    
    # 获取所有文件
    files = get_desensitized_files()
    
    if not files:
        print("未找到需要处理的文件")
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
        file_stem = input_file.stem
        converter_path = None
        
        # 步骤1: 生成转换器代码
        if not args.skip_generation:
            success, converter_path = generate_converter(input_file, args.verbose)
            if success:
                success_generation += 1
            else:
                failed_files.append((input_file.name, "代码生成失败"))
                continue
        else:
            # 如果跳过生成，尝试查找现有的转换器
            converter_dir = Path("converters/by_name") / file_stem
            converter_path = converter_dir / f"{file_stem}_converter.py"
            
            # 检查是否有版本号
            if not converter_path.exists():
                versioned_files = list(converter_dir.glob(f"{file_stem}_converter_v*.py"))
                if versioned_files:
                    versioned_files.sort(key=lambda x: int(x.stem.split("_v")[-1]) if "_v" in x.stem else -1)
                    converter_path = versioned_files[-1]
            
            if not converter_path.exists():
                print(f"⚠ 未找到转换器: {converter_path}，跳过文件 {input_file.name}")
                failed_files.append((input_file.name, "未找到转换器"))
                continue
        
        # 步骤2: 使用转换器解析文件
        if not args.skip_parsing and converter_path:
            output_file = Path("output/json") / f"{file_stem}.json"
            success = run_converter(str(converter_path), input_file, output_file, args.verbose)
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

