"""
格式分类器：分析文件并识别格式类型
"""
import os
import re
from typing import Dict, List, Any, Tuple
from collections import Counter
from pathlib import Path


# 格式类型定义
FORMAT_TYPES = {
    "fqcjfs_format": "FQCJFS格式 - 键值对+表格混合格式",
    "fqcjgd_format": "FQCJGD格式 - 键值对为主格式",
    "tabular_heavy_format": "表格为主格式",
    "keyvalue_format": "纯键值对格式",
    "mixed_format": "混合格式（默认）",
}


def classify_format(file_path: str) -> str:
    """
    分类单个文件的格式类型
    
    Args:
        file_path: 文件路径
        
    Returns:
        格式类型标识符
    """
    # 基于文件名的快速分类
    filename = os.path.basename(file_path).upper()
    
    if filename.startswith("FQCJFS_"):
        return "fqcjfs_format"
    elif filename.startswith("FQCJGD_"):
        return "fqcjgd_format"
    elif filename.startswith("FQGINE_") or filename.startswith("FQMNID_") or filename.startswith("FQXINF_"):
        # 这些可能是类似的格式，需要进一步分析
        return _analyze_content_format(file_path)
    
    # 基于内容分析
    return _analyze_content_format(file_path)


def _analyze_content_format(file_path: str) -> str:
    """
    基于文件内容分析格式类型
    
    Args:
        file_path: 文件路径
        
    Returns:
        格式类型标识符
    """
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            lines = [line.rstrip("\n\r") for line in f.readlines()[:100]]
    except Exception:
        return "mixed_format"
    
    if not lines:
        return "mixed_format"
    
    # 统计特征
    features = {
        "key_value_count": 0,
        "table_marker_count": 0,
        "table_row_count": 0,
        "section_header_count": 0,
    }
    
    # 键值对模式：key : value 或 key=value
    kv_pattern = re.compile(r"^[^\s:]+[:\s]+[:\s]+.*$")
    kv_pattern2 = re.compile(r"^[^\s=]+\s*=\s*.+$")
    
    # 表格标记：+、-、| 的组合
    table_pattern = re.compile(r"^[\+\-\|]+$")
    table_row_pattern = re.compile(r"^\|.*\|.*$")
    
    # 节段标题：以多个-或=开头
    section_pattern = re.compile(r"^[-=]{3,}.*[-=]{3,}$")
    
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        
        # 检测键值对
        if kv_pattern.match(stripped) or kv_pattern2.match(stripped):
            features["key_value_count"] += 1
        
        # 检测表格标记
        if table_pattern.match(stripped):
            features["table_marker_count"] += 1
        
        # 检测表格行
        if table_row_pattern.match(stripped):
            features["table_row_count"] += 1
        
        # 检测节段标题
        if section_pattern.match(stripped):
            features["section_header_count"] += 1
    
    total_non_empty = len([l for l in lines if l.strip()])
    if total_non_empty == 0:
        return "mixed_format"
    
    # 计算比例
    kv_ratio = features["key_value_count"] / total_non_empty
    table_ratio = (features["table_marker_count"] + features["table_row_count"]) / total_non_empty
    
    # FQCJFS格式特征：键值对和表格混合，都有一定比例
    if kv_ratio > 0.2 and table_ratio > 0.1:
        return "fqcjfs_format"
    
    # FQCJGD格式特征：主要是键值对，表格较少
    if kv_ratio > 0.3 and table_ratio < 0.15:
        return "fqcjgd_format"
    
    # 表格为主格式
    if table_ratio > 0.2:
        return "tabular_heavy_format"
    
    # 纯键值对格式
    if kv_ratio > 0.4:
        return "keyvalue_format"
    
    # 默认混合格式
    return "mixed_format"


def analyze_all_formats(data_dir: str) -> Dict[str, List[str]]:
    """
    分析目录下所有文件的格式类型
    
    Args:
        data_dir: 数据目录路径
        
    Returns:
        格式类型到文件列表的映射
    """
    format_files = {}
    
    if not os.path.exists(data_dir):
        return format_files
    
    for filename in os.listdir(data_dir):
        file_path = os.path.join(data_dir, filename)
        if os.path.isfile(file_path) and not filename.startswith("."):
            format_type = classify_format(file_path)
            if format_type not in format_files:
                format_files[format_type] = []
            format_files[format_type].append(filename)
    
    return format_files


def get_format_description(format_type: str) -> str:
    """
    获取格式类型的描述
    
    Args:
        format_type: 格式类型标识符
        
    Returns:
        格式描述
    """
    return FORMAT_TYPES.get(format_type, "未知格式")


def get_format_features(format_type: str) -> Dict[str, Any]:
    """
    获取格式类型的特征描述
    
    Args:
        format_type: 格式类型标识符
        
    Returns:
        格式特征字典
    """
    features = {
        "fqcjfs_format": {
            "description": "FQCJFS格式 - 键值对+表格混合格式",
            "characteristics": [
                "包含键值对格式（key : value）",
                "包含表格格式（使用+、-、|符号）",
                "键值对和表格混合出现",
                "通常有节段标题（使用-或=分隔）",
            ],
            "parsing_strategy": "先提取键值对，再解析表格",
        },
        "fqcjgd_format": {
            "description": "FQCJGD格式 - 键值对为主格式",
            "characteristics": [
                "主要包含键值对格式",
                "表格较少或没有",
                "可能有节段标题",
                "数据以键值对形式组织",
            ],
            "parsing_strategy": "重点提取键值对，处理节段结构",
        },
        "tabular_heavy_format": {
            "description": "表格为主格式",
            "characteristics": [
                "主要包含表格数据",
                "使用+、-、|等符号构成表格",
                "可能有表头",
                "数据以行列形式组织",
            ],
            "parsing_strategy": "重点解析表格结构，提取行列数据",
        },
        "keyvalue_format": {
            "description": "纯键值对格式",
            "characteristics": [
                "主要包含键值对",
                "格式统一（key: value 或 key=value）",
                "可能有层次结构",
            ],
            "parsing_strategy": "提取键值对，处理层次结构",
        },
        "mixed_format": {
            "description": "混合格式（默认）",
            "characteristics": [
                "包含多种格式特征",
                "没有明显的单一格式主导",
            ],
            "parsing_strategy": "通用解析策略，适应多种格式",
        },
    }
    
    return features.get(format_type, features["mixed_format"])

