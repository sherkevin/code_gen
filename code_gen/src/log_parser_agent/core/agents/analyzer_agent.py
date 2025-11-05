"""
分析 Agent：分析日志文件结构，检测模式
"""
from typing import Dict, Any
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseChatModel

from ..tools import (
    analyze_file_structure,
    generate_analysis_summary,
    detect_pattern_type,
    extract_key_value_pairs,
    extract_tabular_structure,
    extract_hierarchical_structure,
    analyze_sections,
)


class AnalyzerAgent:
    """分析 Agent"""
    
    def __init__(self, llm: BaseChatModel):
        """
        初始化分析 Agent
        
        Args:
            llm: 语言模型实例
        """
        self.llm = llm
    
    def analyze(self, file_path: str) -> Dict[str, Any]:
        """
        分析日志文件
        
        Args:
            file_path: 文件路径
            
        Returns:
            分析结果
        """
        # 使用工具进行基础分析
        file_analysis = analyze_file_structure(file_path)
        
        # 使用模式检测工具
        lines = file_analysis.get("sample_lines", [])
        pattern_type = detect_pattern_type(lines)
        
        pattern_info = {
            "pattern_type": pattern_type,
        }
        
        # 根据模式类型提取详细信息
        if pattern_type == "key_value":
            pattern_info["key_value_pairs"] = extract_key_value_pairs(lines)[:10]
        elif pattern_type == "tabular":
            pattern_info["tabular_info"] = extract_tabular_structure(lines)
        elif pattern_type == "hierarchical":
            pattern_info["hierarchical_info"] = extract_hierarchical_structure(lines)
        
        pattern_info["sections"] = analyze_sections(lines)
        
        # 使用 LLM 进行高级分析
        llm_analysis = self._llm_analyze(file_analysis, pattern_info)
        
        return {
            "file_analysis": file_analysis,
            "pattern_info": pattern_info,
            "llm_analysis": llm_analysis,
            "summary": generate_analysis_summary(file_analysis),
        }
    
    def _llm_analyze(self, file_analysis: Dict[str, Any], pattern_info: Dict[str, Any]) -> Dict[str, Any]:
        """使用 LLM 进行高级分析"""
        system_prompt = """你是一个日志文件分析专家。你的任务是分析日志文件的结构和模式，提供深入的分析见解。

分析结果应该包括：
1. 文件的主要结构特征
2. 数据组织的模式（键值对、表格、层次结构等）
3. 建议的解析策略
4. 需要注意的特殊情况或边界情况

请以JSON格式返回分析结果。"""

        user_prompt = f"""请分析以下日志文件信息：

文件分析结果：
{file_analysis}

模式信息：
{pattern_info}

请提供详细的分析报告和建议的解析策略。"""

        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
            
            response = self.llm.invoke(messages)
            return {
                "analysis": response.content,
                "success": True,
            }
        except Exception as e:
            return {
                "error": str(e),
                "success": False,
            }

