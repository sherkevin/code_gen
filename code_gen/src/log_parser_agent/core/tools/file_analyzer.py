"""
文件分析工具：分析日志文件结构，检测模式
"""
import re
from typing import Dict, List, Any, Tuple, Optional
from collections import Counter


def analyze_file_structure(file_path: str, sample_lines: Optional[int] = None) -> Dict[str, Any]:
    """
    分析日志文件结构（优化采样：前100行、中间100行、后50行）
    
    Args:
        file_path: 文件路径
        sample_lines: 已废弃，保留以保持兼容性
        
    Returns:
        分析结果字典
    """
    import random
    
    analysis = {
        "file_path": file_path,
        "total_lines": 0,
        "sample_lines": [],
        "delimiters": [],
        "patterns": {
            "key_value": [],
            "tabular": False,
            "hierarchical": False,
            "sections": [],
        },
        "data_types": {
            "dates": [],
            "numbers": [],
            "strings": [],
        },
        "encoding": "utf-8",
    }
    
    try:
        # 首先读取所有行以获取总行数
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            all_lines = [line.rstrip("\n\r") for line in f]
            analysis["total_lines"] = len(all_lines)
        
        # 优化采样策略：前100行 + 中间随机100行 + 后50行
        sample_lines_list = []
        
        # 1. 前100行（头部识别）
        sample_lines_list.extend(all_lines[:100])
        
        # 2. 中间随机100行（结构识别）
        if analysis["total_lines"] > 200:
            middle_start = 100
            middle_end = max(100, analysis["total_lines"] - 50)
            if middle_end > middle_start:
                # 随机选择中间区域的100行
                middle_indices = random.sample(
                    range(middle_start, middle_end),
                    min(100, middle_end - middle_start)
                )
                middle_indices.sort()
                for idx in middle_indices:
                    sample_lines_list.append(all_lines[idx])
        
        # 3. 后50行（尾部识别）
        if analysis["total_lines"] > 150:
            sample_lines_list.extend(all_lines[-50:])
        
        analysis["sample_lines"] = sample_lines_list
        
    except Exception as e:
        analysis["error"] = str(e)
        return analysis
    
    # 检测分隔符
    delimiters = _detect_delimiters(sample_lines_list)
    analysis["delimiters"] = delimiters
    
    # 检测模式
    analysis["patterns"] = _detect_patterns(sample_lines_list)
    
    # 检测数据类型
    analysis["data_types"] = _detect_data_types(sample_lines_list)
    
    return analysis


def _detect_delimiters(lines: List[str]) -> List[str]:
    """检测文件中的分隔符"""
    delimiter_candidates = [
        ("\t", "tab"),
        (",", "comma"),
        ("|", "pipe"),
        (";", "semicolon"),
        (" ", "space"),
        (":", "colon"),
    ]
    
    delimiter_scores = {}
    for delim_char, delim_name in delimiter_candidates:
        count = sum(line.count(delim_char) for line in lines if line.strip())
        if count > 0:
            delimiter_scores[delim_name] = {
                "char": delim_char,
                "count": count,
                "frequency": count / len([l for l in lines if l.strip()]) if lines else 0,
            }
    
    # 返回频率最高的分隔符
    if delimiter_scores:
        sorted_delims = sorted(
            delimiter_scores.items(),
            key=lambda x: x[1]["frequency"],
            reverse=True
        )
        return [sorted_delims[0][0]]
    
    return []


def _detect_patterns(lines: List[str]) -> Dict[str, Any]:
    """检测数据模式"""
    patterns = {
        "key_value": [],
        "tabular": False,
        "hierarchical": False,
        "sections": [],
    }
    
    if not lines:
        return patterns
    
    # 检测键值对模式 (key: value 或 key=value)
    key_value_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)\s*[:=]\s*(.+)")
    key_value_matches = []
    for line in lines[:50]:  # 检查前50行
        match = key_value_pattern.match(line.strip())
        if match:
            key_value_matches.append({
                "key": match.group(1),
                "value": match.group(2).strip(),
            })
    
    if key_value_matches:
        patterns["key_value"] = key_value_matches[:10]  # 保留前10个示例
    
    # 检测表格模式（多行具有相同的列数）
    if len(lines) > 2:
        column_counts = []
        for line in lines[:20]:
            stripped = line.strip()
            if stripped and not stripped.startswith(("+", "-", "|")) and ":" not in stripped:
                # 统计分隔符分隔的列数
                for delim in ["\t", ",", "|", ";"]:
                    if delim in line:
                        cols = line.split(delim)
                        column_counts.append(len(cols))
                        break
        
        if column_counts:
            counter = Counter(column_counts)
            most_common = counter.most_common(1)[0]
            if most_common[1] >= 3:  # 至少3行具有相同列数
                patterns["tabular"] = True
                patterns["column_count"] = most_common[0]
    
    # 检测层次结构（缩进或嵌套）
    indent_levels = []
    for line in lines[:50]:
        if line.strip():
            indent = len(line) - len(line.lstrip())
            if indent > 0:
                indent_levels.append(indent)
    
    if indent_levels:
        counter = Counter(indent_levels)
        if len(counter) >= 2:
            patterns["hierarchical"] = True
    
    # 检测节段（以特定字符开头或包含分隔线）
    section_indicators = ["+", "-", "=", "*"]
    for i, line in enumerate(lines):
        stripped = line.strip()
        if not stripped:
            continue
        if any(stripped.startswith(ind) * 3 for ind in section_indicators):  # 至少3个重复字符
            patterns["sections"].append({
                "line": i,
                "content": stripped[:50],
            })
    
    return patterns


def _detect_data_types(lines: List[str]) -> Dict[str, List[str]]:
    """检测数据类型"""
    data_types = {
        "dates": [],
        "numbers": [],
        "strings": [],
    }
    
    # 日期模式（参考 desensitize.py）
    date_patterns = [
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}",
        r"\d{4}-\d{2}-\d{2}",
        r"\d{2}/\d{2}/\d{4}",
        r"\d{8}",
    ]
    
    # 数字模式
    number_patterns = [
        r"-?\d+\.\d+",  # 浮点数
        r"-?\d+",       # 整数
    ]
    
    for line in lines[:100]:
        # 检测日期
        for pattern in date_patterns:
            matches = re.findall(pattern, line)
            if matches:
                data_types["dates"].extend(matches[:3])
                break
        
        # 检测数字
        for pattern in number_patterns:
            matches = re.findall(pattern, line)
            if matches:
                data_types["numbers"].extend(matches[:5])
                break
        
        # 检测字符串（字母单词）
        words = re.findall(r"[A-Za-z]{3,}", line)
        if words:
            data_types["strings"].extend(words[:5])
    
    # 去重并限制数量
    data_types["dates"] = list(set(data_types["dates"]))[:10]
    data_types["numbers"] = list(set(data_types["numbers"]))[:20]
    data_types["strings"] = list(set(data_types["strings"]))[:30]
    
    return data_types


def generate_analysis_summary(analysis: Dict[str, Any]) -> str:
    """生成分析摘要文本"""
    summary_lines = [
        f"文件路径: {analysis['file_path']}",
        f"总行数: {analysis['total_lines']}",
        f"采样行数: {len(analysis['sample_lines'])}",
    ]
    
    if analysis.get("delimiters"):
        summary_lines.append(f"检测到的分隔符: {', '.join(analysis['delimiters'])}")
    
    patterns = analysis.get("patterns", {})
    if patterns.get("key_value"):
        summary_lines.append(f"键值对模式: 检测到 {len(patterns['key_value'])} 个示例")
    if patterns.get("tabular"):
        summary_lines.append(f"表格模式: 是 (列数: {patterns.get('column_count', '未知')})")
    if patterns.get("hierarchical"):
        summary_lines.append("层次结构: 是")
    if patterns.get("sections"):
        summary_lines.append(f"节段: {len(patterns['sections'])} 个")
    
    data_types = analysis.get("data_types", {})
    if data_types.get("dates"):
        summary_lines.append(f"日期数据: {len(data_types['dates'])} 个示例")
    if data_types.get("numbers"):
        summary_lines.append(f"数字数据: {len(data_types['numbers'])} 个示例")
    
    return "\n".join(summary_lines)

