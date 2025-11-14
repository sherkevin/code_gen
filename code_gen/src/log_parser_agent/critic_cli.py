"""
Critic命令：根据评判反馈优化现有转换器代码
"""
import argparse
import os
import sys
from pathlib import Path

from .cli import find_next_version_path
from .core.llm_client import create_llm
from .core.agents import TabularAgent, KVAgent, DescriptionAgent
from .core.tools.code_parser import (
    parse_code_sections,
    extract_section_code,
    replace_section_code
)
from .core.tools.critic_parser import (
    parse_critic_feedback,
    has_feedback,
    get_feedback_summary
)


def main():
    """Critic命令主函数"""
    parser = argparse.ArgumentParser(
        description="根据评判反馈优化现有转换器代码",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 基本用法
  %(prog)s converters/by_name/test_mask/test_mask_converter.py --feedback feedback.md
  
  # 指定输出路径
  %(prog)s converters/by_name/test_mask/test_mask_converter.py --feedback feedback.md -o converters/new_version.py
  
  # 启用详细输出
  %(prog)s converters/by_name/test_mask/test_mask_converter.py --feedback feedback.md -v
        """,
    )
    parser.add_argument(
        "converter_file",
        help="现有转换器文件路径"
    )
    parser.add_argument(
        "--feedback", "-f",
        required=True,
        help="评判反馈文件路径（Markdown格式）"
    )
    parser.add_argument(
        "-o", "--output",
        default=None,
        help="输出文件路径（默认：自动创建新版本）"
    )
    parser.add_argument(
        "--config",
        default=None,
        help="LLM 配置文件路径（默认：config/llm_config.toml）"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="启用详细输出"
    )
    
    args = parser.parse_args()
    
    # 检查输入文件
    if not os.path.exists(args.converter_file):
        print(f"错误: 转换器文件不存在: {args.converter_file}")
        sys.exit(1)
    
    if not os.path.exists(args.feedback):
        print(f"错误: 反馈文件不存在: {args.feedback}")
        sys.exit(1)
    
    # 读取转换器代码
    try:
        with open(args.converter_file, "r", encoding="utf-8") as f:
            original_code = f.read()
    except Exception as e:
        print(f"错误: 无法读取转换器文件: {e}")
        sys.exit(1)
    
    # 读取评判反馈
    try:
        with open(args.feedback, "r", encoding="utf-8") as f:
            feedback_content = f.read()
    except Exception as e:
        print(f"错误: 无法读取反馈文件: {e}")
        sys.exit(1)
    
    # 解析代码块
    if args.verbose:
        print("📋 [Critic] 解析代码块...")
    sections = parse_code_sections(original_code)
    
    if not sections:
        print("⚠️  警告: 未找到代码块标记，代码可能不是由本系统生成的")
        print("   提示: 代码块标记格式为 # SECTION: XXX_START / # SECTION: XXX_END")
    
    # 解析评判反馈
    if args.verbose:
        print("📋 [Critic] 解析评判反馈...")
    feedback_dict = parse_critic_feedback(feedback_content)
    
    if not has_feedback(feedback_dict):
        print("⚠️  警告: 未找到有效的评判反馈内容")
        sys.exit(1)
    
    if args.verbose:
        print("📊 [Critic] 反馈摘要:")
        print(get_feedback_summary(feedback_dict))
        print()
    
    # 初始化LLM
    try:
        # 确定配置文件路径
        config_path = args.config
        if not config_path:
            current_file = os.path.abspath(__file__)
            project_root = os.path.dirname(os.path.dirname(os.path.dirname(current_file)))
            default_config = os.path.join(project_root, "config", "llm_config.toml")
            if os.path.exists(default_config):
                config_path = default_config
        
        llm = create_llm(config_path)
        if args.verbose:
            print("✓ [Critic] LLM 初始化成功")
    except Exception as e:
        print(f"✗ [Critic] LLM 初始化失败: {e}")
        sys.exit(1)
    
    # 初始化Agents
    tabular_agent = TabularAgent(llm)
    kv_agent = KVAgent(llm)
    description_agent = DescriptionAgent(llm)
    
    # 优化代码
    optimized_code = original_code
    optimized_sections = []
    
    if args.verbose:
        print("\n" + "=" * 60)
        print("开始优化代码块")
        print("=" * 60 + "\n")
    
    # 根据反馈优化对应的代码块
    if feedback_dict.get("table") and "table" in sections:
        if args.verbose:
            print("📊 [Critic] 优化表格代码块...")
        section_code = extract_section_code(optimized_code, "table")
        if section_code:
            optimized_section = tabular_agent.optimize_section(
                section_code,
                feedback_dict["table"],
                optimized_code
            )
            optimized_code = replace_section_code(optimized_code, "table", optimized_section)
            optimized_sections.append("table")
    
    if feedback_dict.get("kv") and "kv" in sections:
        if args.verbose:
            print("🔑 [Critic] 优化KV代码块...")
        section_code = extract_section_code(optimized_code, "kv")
        if section_code:
            optimized_section = kv_agent.optimize_section(
                section_code,
                feedback_dict["kv"],
                optimized_code
            )
            optimized_code = replace_section_code(optimized_code, "kv", optimized_section)
            optimized_sections.append("kv")
    
    if feedback_dict.get("description") and "description" in sections:
        if args.verbose:
            print("📝 [Critic] 优化描述性代码块...")
        section_code = extract_section_code(optimized_code, "description")
        if section_code:
            optimized_section = description_agent.optimize_section(
                section_code,
                feedback_dict["description"],
                optimized_code
            )
            optimized_code = replace_section_code(optimized_code, "description", optimized_section)
            optimized_sections.append("description")
    
    # 如果有整体评价，所有Agent都参与优化
    if feedback_dict.get("overall"):
        if args.verbose:
            print("🌐 [Critic] 根据整体评价优化所有相关代码块...")
        
        overall_feedback = feedback_dict["overall"]
        
        # 优化表格部分
        if "table" in sections:
            section_code = extract_section_code(optimized_code, "table")
            if section_code:
                optimized_section = tabular_agent.optimize_section(
                    section_code,
                    f"整体评价: {overall_feedback}",
                    optimized_code
                )
                optimized_code = replace_section_code(optimized_code, "table", optimized_section)
                if "table" not in optimized_sections:
                    optimized_sections.append("table")
        
        # 优化KV部分
        if "kv" in sections:
            section_code = extract_section_code(optimized_code, "kv")
            if section_code:
                optimized_section = kv_agent.optimize_section(
                    section_code,
                    f"整体评价: {overall_feedback}",
                    optimized_code
                )
                optimized_code = replace_section_code(optimized_code, "kv", optimized_section)
                if "kv" not in optimized_sections:
                    optimized_sections.append("kv")
        
        # 优化描述部分
        if "description" in sections:
            section_code = extract_section_code(optimized_code, "description")
            if section_code:
                optimized_section = description_agent.optimize_section(
                    section_code,
                    f"整体评价: {overall_feedback}",
                    optimized_code
                )
                optimized_code = replace_section_code(optimized_code, "description", optimized_section)
                if "description" not in optimized_sections:
                    optimized_sections.append("description")
    
    # 确定输出路径
    if args.output:
        output_path = args.output
    else:
        # 自动创建新版本
        output_path = find_next_version_path(args.converter_file)
        if output_path != args.converter_file:
            if args.verbose:
                print(f"信息: 自动创建新版本: {output_path}")
    
    # 保存优化后的代码
    try:
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(optimized_code)
        
        if args.verbose:
            print("\n" + "=" * 60)
            print("优化完成")
            print("=" * 60)
        
        print(f"✓ [Critic] 代码优化成功: {output_path}")
        if optimized_sections:
            print(f"   已优化的代码块: {', '.join(optimized_sections)}")
        else:
            print("   注意: 未找到对应的代码块进行优化")
        
    except Exception as e:
        print(f"✗ [Critic] 保存文件失败: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

