"""
统一的日志配置模块
"""
import logging
import os
import sys
from pathlib import Path
from logging.handlers import RotatingFileHandler
from typing import Optional


def get_project_root() -> Path:
    """
    获取项目根目录
    
    Returns:
        项目根目录的Path对象
    """
    # 从当前文件位置找到项目根目录
    # logger.py 位于: src/log_parser_agent/core/utils/logger.py
    # 需要向上4级到项目根目录
    current_file = Path(__file__).resolve()
    project_root = current_file.parent.parent.parent.parent.parent
    return project_root


def setup_logger(
    name: str = "log_parser_agent",
    log_file: Optional[str] = None,
    log_level: int = logging.INFO,
    console_level: int = logging.INFO,
    file_level: int = logging.DEBUG,
    max_bytes: int = 10 * 1024 * 1024,  # 10MB
    backup_count: int = 5
) -> logging.Logger:
    """
    设置并返回配置好的logger
    
    Args:
        name: logger名称
        log_file: 日志文件路径（如果为None，则使用默认路径）
        log_level: 根日志级别
        console_level: 控制台输出级别
        file_level: 文件输出级别
        max_bytes: 日志文件最大大小（字节）
        backup_count: 保留的备份文件数量
    
    Returns:
        配置好的logger实例
    """
    logger = logging.getLogger(name)
    
    # 避免重复添加handler
    if logger.handlers:
        return logger
    
    logger.setLevel(log_level)
    
    # 创建格式器
    detailed_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    simple_formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # 控制台handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(console_level)
    console_handler.setFormatter(simple_formatter)
    logger.addHandler(console_handler)
    
    # 文件handler（如果指定了日志文件）
    if log_file:
        # 确保日志目录存在
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        # 使用RotatingFileHandler实现日志轮转
        file_handler = RotatingFileHandler(
            log_file,
            maxBytes=max_bytes,
            backupCount=backup_count,
            encoding='utf-8'
        )
        file_handler.setLevel(file_level)
        file_handler.setFormatter(detailed_formatter)
        logger.addHandler(file_handler)
    else:
        # 使用默认日志文件路径
        project_root = get_project_root()
        log_dir = project_root / "log"
        log_dir.mkdir(exist_ok=True)
        default_log_file = log_dir / "log_parser_agent.log"
        
        file_handler = RotatingFileHandler(
            str(default_log_file),
            maxBytes=max_bytes,
            backupCount=backup_count,
            encoding='utf-8'
        )
        file_handler.setLevel(file_level)
        file_handler.setFormatter(detailed_formatter)
        logger.addHandler(file_handler)
    
    return logger


def get_logger(name: Optional[str] = None) -> logging.Logger:
    """
    获取logger实例（如果不存在则创建）
    
    Args:
        name: logger名称，如果为None则使用默认名称
    
    Returns:
        logger实例
    """
    if name is None:
        name = "log_parser_agent"
    
    logger = logging.getLogger(name)
    
    # 如果logger还没有配置，使用默认配置
    if not logger.handlers:
        return setup_logger(name)
    
    return logger

