"""
路径工具模块：统一管理所有路径计算逻辑
"""
import os
import re
from pathlib import Path
from typing import Optional


def get_project_root() -> Path:
    """
    获取项目根目录
    
    Returns:
        项目根目录的Path对象
    """
    # 从当前文件位置找到项目根目录
    # path_utils.py 位于: src/log_parser_agent/core/utils/path_utils.py
    # 需要向上4级到项目根目录
    current_file = Path(__file__).resolve()
    project_root = current_file.parent.parent.parent.parent.parent
    return project_root


def get_config_path(config_path: Optional[str] = None) -> Path:
    """
    获取配置文件路径
    
    Args:
        config_path: 指定的配置文件路径（如果为None，则使用默认路径）
    
    Returns:
        配置文件路径的Path对象
    
    Raises:
        FileNotFoundError: 如果配置文件不存在
    """
    if config_path:
        config_path_obj = Path(config_path)
        if not config_path_obj.is_absolute():
            # 如果是相对路径，转换为绝对路径（相对于项目根目录）
            project_root = get_project_root()
            config_path_obj = project_root / config_path
    else:
        # 使用默认路径
        project_root = get_project_root()
        config_path_obj = project_root / "config" / "llm_config.toml"
    
    if not config_path_obj.exists():
        raise FileNotFoundError(f"配置文件未找到: {config_path_obj}")
    
    return config_path_obj


def find_next_version_path(base_path: str) -> str:
    """
    找到下一个可用的版本号路径
    
    如果文件已存在，则查找 v0, v1, v2... 等版本，返回第一个不存在的版本路径。
    如果基础路径不存在，直接返回基础路径。
    
    Args:
        base_path: 基础文件路径（不含版本号）
        
    Returns:
        可用的文件路径（如果基础路径存在则包含版本号）
    
    Raises:
        ValueError: 如果版本号超出限制（超过9999）
    """
    base_path_obj = Path(base_path)
    
    # 如果基础路径不存在，直接返回
    if not base_path_obj.exists():
        return base_path
    
    # 提取基础路径的目录、文件名和扩展名
    base_dir = base_path_obj.parent
    base_stem = base_path_obj.stem  # 不含扩展名的文件名
    base_suffix = base_path_obj.suffix  # 扩展名（包含点）
    
    # 检查 base_stem 是否已经包含版本号（如 test_mask_converter_v0）
    # 如果包含，需要先提取真正的基名
    version_pattern = r"_v(\d+)$"
    match = re.search(version_pattern, base_stem)
    if match:
        # 移除版本号部分
        base_stem = base_stem[:match.start()]
    
    # 查找下一个可用版本号（从 v0 开始）
    version = 0
    while True:
        versioned_stem = f"{base_stem}_v{version}"
        versioned_path = base_dir / f"{versioned_stem}{base_suffix}"
        
        if not versioned_path.exists():
            return str(versioned_path)
        
        version += 1
        
        # 防止无限循环（最多到 v9999）
        if version > 9999:
            raise ValueError(f"版本号超出限制，已存在超过 9999 个版本: {base_path}")


def get_converter_path(input_file: str, base_dir: str = "converters") -> str:
    """
    根据输入文件确定转换器的存储路径
    
    规则：
    1. 按文件扩展名分类：converters/by_type/{ext}/
    2. 按文件名分类：converters/by_name/{filename}/
    
    如果目标文件已存在，会自动添加版本号（v0, v1, v2...）以保留之前的版本。
    
    Args:
        input_file: 输入文件路径
        base_dir: 基础目录（相对于项目根目录）
        
    Returns:
        转换器文件路径（如果文件已存在则包含版本号）
    """
    project_root = get_project_root()
    input_path = Path(input_file)
    file_name = input_path.stem  # 不带扩展名的文件名
    file_ext = input_path.suffix.lstrip(".")  # 扩展名（不含点）
    
    if not file_ext:
        file_ext = "unknown"
    
    # 使用 by_name 组织：converters/by_name/{filename}/{filename}_converter.py
    converter_dir = project_root / base_dir / "by_name" / file_name
    converter_path = converter_dir / f"{file_name}_converter.py"
    
    # 检查文件是否存在，如果存在则找到下一个版本号
    final_path = find_next_version_path(str(converter_path))
    
    return final_path


def get_log_file_path(input_file: str, log_dir: str = "log") -> str:
    """
    根据输入文件路径生成日志文件路径
    
    Args:
        input_file: 输入文件路径
        log_dir: 日志目录（相对于项目根目录）
        
    Returns:
        日志文件路径
    """
    from datetime import datetime
    
    project_root = get_project_root()
    input_path = Path(input_file)
    file_stem = input_path.stem
    
    # 生成时间戳（格式：YYYYMMDD_HHMMSS）
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # 生成日志文件名：{filename}_{timestamp}.log
    log_filename = f"{file_stem}_{timestamp}.log"
    
    # 返回完整路径
    log_path = project_root / log_dir / log_filename
    return str(log_path)

