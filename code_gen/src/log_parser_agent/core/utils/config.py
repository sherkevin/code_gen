"""
配置管理模块：统一管理配置加载和验证
"""
import os
import tomli
from pathlib import Path
from typing import Dict, Any, Optional

from .path_utils import get_project_root, get_config_path


def load_llm_config(config_path: Optional[str] = None) -> Dict[str, Any]:
    """
    加载 LLM 配置文件
    
    Args:
        config_path: 配置文件路径，如果为 None 则使用默认路径
    
    Returns:
        配置字典
    
    Raises:
        FileNotFoundError: 如果配置文件不存在
        ValueError: 如果配置格式错误或缺少必要字段
    """
    config_file = get_config_path(config_path)
    
    try:
        with open(config_file, "rb") as f:
            config = tomli.load(f)
    except Exception as e:
        raise ValueError(f"无法加载配置文件 {config_file}: {e}")
    
    # 验证配置完整性
    validate_config(config)
    
    return config


def validate_config(config: Dict[str, Any]) -> None:
    """
    验证配置完整性
    
    Args:
        config: 配置字典
    
    Raises:
        ValueError: 如果配置缺少必要字段或格式不正确
    """
    # 检查model_provider
    if "model_provider" not in config:
        raise ValueError("配置缺少 model_provider 字段")
    
    model_provider = config.get("model_provider")
    
    # 检查model_providers
    if "model_providers" not in config:
        raise ValueError("配置缺少 model_providers 字段")
    
    providers = config.get("model_providers", {})
    
    if not isinstance(providers, dict):
        raise ValueError("model_providers 必须是字典类型")
    
    # 检查指定的provider是否存在
    if model_provider not in providers:
        raise ValueError(f"未找到 {model_provider} 配置")
    
    provider_config = providers[model_provider]
    
    # 检查provider配置的必要字段
    required_fields = ["API_KEY", "base_url"]
    for field in required_fields:
        if field not in provider_config:
            raise ValueError(f"{model_provider} 配置缺少必要字段: {field}")
    
    # 检查model字段
    if "model" not in config:
        raise ValueError("配置缺少 model 字段")


def get_default_config() -> Dict[str, Any]:
    """
    获取默认配置
    
    Returns:
        默认配置字典
    """
    return {
        "model_provider": "chrisapi",
        "model": "gpt-5",
        "model_providers": {
            "chrisapi": {
                "API_KEY": "",
                "base_url": ""
            }
        }
    }

