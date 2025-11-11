"""
格式选择 Agent：快速识别文件格式并返回格式类型
"""
from typing import Dict, Any
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import SystemMessage, HumanMessage

from ..tools.format_classifier import (
    classify_format,
    get_format_description,
    get_format_features,
)
from ..tools.file_analyzer import analyze_file_structure


class FormatSelectorAgent:
    """格式选择 Agent - 快速识别文件格式"""

    def __init__(self, llm: BaseChatModel):
        """
        初始化格式选择 Agent

        Args:
            llm: 语言模型实例
        """
        self.llm = llm

    def select_format(self, file_path: str) -> Dict[str, Any]:
        """
        快速分析文件特征并选择格式类型

        Args:
            file_path: 文件路径

        Returns:
            格式选择结果，包含格式类型和相关信息
        """
        print("🔀 [格式选择 Agent] 开始分析文件格式...")

        # 使用格式分类器进行快速分类
        format_type = classify_format(file_path)

        # 如果分类不确定，使用LLM进行深入分析
        confidence = self._calculate_confidence(file_path, format_type)
        if confidence < 0.7:
            format_type = self._llm_format_selection(file_path, format_type)

        # 获取格式特征
        format_features = get_format_features(format_type)

        # 确定对应的分析器和生成器
        analyzer_type, generator_type = self._get_agent_types(format_type)

        result = {
            "format_type": format_type,
            "format_description": get_format_description(format_type),
            "format_features": format_features,
            "analyzer_type": analyzer_type,
            "generator_type": generator_type,
            "confidence": confidence,
        }

        print(f"✓ [格式选择 Agent] 格式识别完成: {format_type} -> {analyzer_type}/{generator_type}")
        return result

    def _calculate_confidence(self, file_path: str, format_type: str) -> float:
        """
        计算格式识别的置信度

        Args:
            file_path: 文件路径
            format_type: 识别的格式类型

        Returns:
            置信度分数 (0.0-1.0)
        """
        # 基于文件名的快速分类置信度较高
        filename = file_path.upper()
        if filename.startswith("FQCJFS_") and format_type == "fqcjfs_format":
            return 0.95
        if filename.startswith("FQCJGD_") and format_type == "fqcjgd_format":
            return 0.95

        # 基于内容的分类置信度中等
        try:
            file_analysis = analyze_file_structure(file_path, sample_lines=50)
            lines = file_analysis.get("sample_lines", [])
            
            if not lines:
                return 0.5

            # 根据格式类型检查特征匹配度
            if format_type == "fqcjfs_format":
                kv_count = sum(1 for line in lines if ": " in line or " : " in line)
                table_count = sum(1 for line in lines if "|" in line or "+" in line or "-" in line)
                if kv_count > 5 and table_count > 3:
                    return 0.85
            elif format_type == "fqcjgd_format":
                kv_count = sum(1 for line in lines if ": " in line or " : " in line)
                if kv_count > 10:
                    return 0.85
            elif format_type == "tabular_heavy_format":
                table_count = sum(1 for line in lines if "|" in line)
                if table_count > 10:
                    return 0.85
            elif format_type == "keyvalue_format":
                kv_count = sum(1 for line in lines if ": " in line or "=" in line)
                if kv_count > 15:
                    return 0.85
        except Exception:
            pass

        return 0.6

    def _llm_format_selection(self, file_path: str, initial_format: str) -> str:
        """
        使用LLM进行格式选择（当快速分类不确定时）

        Args:
            file_path: 文件路径
            initial_format: 初始格式类型

        Returns:
            格式类型标识符
        """
        try:
            file_analysis = analyze_file_structure(file_path, sample_lines=30)
            lines = file_analysis.get("sample_lines", [])[:30]
            sample_content = "\n".join(lines)

            system_prompt = """你是一个文件格式分析专家。你的任务是快速识别日志文件的格式类型。

支持的格式类型：
1. fqcjfs_format - FQCJFS格式：键值对+表格混合格式
2. fqcjgd_format - FQCJGD格式：键值对为主格式
3. tabular_heavy_format - 表格为主格式
4. keyvalue_format - 纯键值对格式
5. mixed_format - 混合格式（默认）

请只返回格式类型标识符（如：fqcjfs_format），不要其他解释。"""

            user_prompt = f"""请分析以下文件内容的格式类型：

文件名: {os.path.basename(file_path)}
文件内容预览（前30行）：
{sample_content}

请返回格式类型标识符："""

            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]

            response = self.llm.invoke(messages)
            format_type = response.content.strip().lower()

            # 验证返回的格式类型
            valid_types = [
                "fqcjfs_format",
                "fqcjgd_format",
                "tabular_heavy_format",
                "keyvalue_format",
                "mixed_format",
            ]
            if format_type in valid_types:
                return format_type
            else:
                print(f"⚠️ [格式选择 Agent] LLM返回无效格式类型: {format_type}，使用初始格式")
                return initial_format

        except Exception as e:
            print(f"⚠️ [格式选择 Agent] LLM格式选择失败: {e}，使用初始格式")
            return initial_format

    def _get_agent_types(self, format_type: str) -> tuple[str, str]:
        """
        根据格式类型获取对应的分析器和生成器类型

        Args:
            format_type: 格式类型标识符

        Returns:
            (analyzer_type, generator_type) 元组
        """
        agent_mapping = {
            "fqcjfs_format": ("fqcjfs_analyzer", "fqcjfs_generator"),
            "fqcjgd_format": ("fqcjgd_analyzer", "fqcjgd_generator"),
            "tabular_heavy_format": ("tabular_analyzer", "tabular_generator"),
            "keyvalue_format": ("keyvalue_analyzer", "keyvalue_generator"),
            "mixed_format": ("mixed_analyzer", "mixed_generator"),
        }

        return agent_mapping.get(format_type, ("mixed_analyzer", "mixed_generator"))


import os

