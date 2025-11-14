"""
命令行入口点
"""
import argparse
import os
import re
import sys
from pathlib import Path

from .workflow import AgentState, create_workflow
from .core.llm_client import create_llm
from .core.agents import (
    AnalyzerAgent, RouterAgent, TabularAgent, KVAgent, DescriptionAgent, ValidatorAgent
)
from .core.memory import ConversationMemory
from .core.tools.conversation_logger import ConversationLogger
from .core.tools.llm_wrapper import LoggingLLMWrapper


def find_next_version_path(base_path: str) -> str:
    """
    找到下一个可用的版本号路径
    
    如果文件已存在，则查找 v0, v1, v2... 等版本，返回第一个不存在的版本路径。
    如果基础路径不存在，直接返回基础路径。
    
    Args:
        base_path: 基础文件路径（不含版本号）
        
    Returns:
        可用的文件路径（如果基础路径存在则包含版本号）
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


def determine_converter_path(input_file: str, base_dir: str = "converters") -> str:
    """
    根据输入文件确定转换器的存储路径
    
    规则：
    1. 按文件扩展名分类：converters/by_type/{ext}/
    2. 按文件名分类：converters/by_name/{filename}/
    
    如果目标文件已存在，会自动添加版本号（v0, v1, v2...）以保留之前的版本。
    
    Args:
        input_file: 输入文件路径
        base_dir: 基础目录
        
    Returns:
        转换器文件路径（如果文件已存在则包含版本号）
    """
    input_path = Path(input_file)
    file_name = input_path.stem  # 不带扩展名的文件名
    file_ext = input_path.suffix.lstrip(".")  # 扩展名（不含点）
    
    if not file_ext:
        file_ext = "unknown"
    
    # 使用 by_name 组织：converters/by_name/{filename}/{filename}_converter.py
    converter_dir = Path(base_dir) / "by_name" / file_name
    converter_path = converter_dir / f"{file_name}_converter.py"
    
    # 确保目录存在（但此时不创建，等保存时再创建）
    # 检查文件是否存在，如果存在则找到下一个版本号
    final_path = find_next_version_path(str(converter_path))
    
    return final_path


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="日志解析代码生成器 Agent - 生成用于将日志文件转换为 JSON 的 Python 代码",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 快速模式（默认）：跳过验证，快速生成
  %(prog)s data/desensitized/test_mask.rpt
  
  # 特定模式：包含完整验证和修正流程
  %(prog)s data/desensitized/test_mask.rpt --specific
  
  # 指定输出路径
  %(prog)s data/desensitized/test_mask.rpt -o converters/custom/converter.py
  
  # 启用详细输出和记忆系统
  %(prog)s data/desensitized/test_mask.rpt -v --memory-file .memory/test_mask.json
        """,
    )
    parser.add_argument(
        "input",
        help="输入日志文件路径（.rpt, .text 等）"
    )
    parser.add_argument(
        "-o", "--output",
        default=None,
        help="输出的 Python 代码文件路径（默认：converters/by_name/{filename}/{filename}_converter.py）",
    )
    parser.add_argument(
        "--config",
        default=None,
        help="LLM 配置文件路径（默认：config/llm_config.toml）",
    )
    parser.add_argument(
        "--memory-file",
        default=None,
        help="记忆存储文件路径（可选）",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="启用详细输出",
    )
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "--fast",
        action="store_true",
        help="快速模式：跳过验证阶段，提升生成速度（默认）",
    )
    mode_group.add_argument(
        "--specific",
        action="store_true",
        help="特定模式：包含完整的验证和修正流程",
    )
    
    args = parser.parse_args()
    
    # 默认使用fast模式（如果两个都没指定）
    if not args.fast and not args.specific:
        args.fast = True
    
    # 检查输入文件
    if not os.path.exists(args.input):
        print(f"错误: 输入文件不存在: {args.input}")
        sys.exit(1)
    
    # 确定输出路径
    if args.output:
        original_path = args.output
        output_path = find_next_version_path(original_path)
        if output_path != original_path:
            print(f"信息: 文件已存在，使用版本号: {output_path}")
    else:
        # 先计算基础路径（不含版本号），用于比较
        input_path = Path(args.input)
        file_name = input_path.stem
        expected_base_path = Path("converters") / "by_name" / file_name / f"{file_name}_converter.py"
        
        # 获取实际输出路径（可能包含版本号）
        output_path = determine_converter_path(args.input)
        
        # 检查是否使用了版本号
        if output_path != str(expected_base_path):
            print(f"信息: 检测到已存在文件，自动添加版本号: {output_path}")
        else:
            print(f"信息: 输出路径自动设置为: {output_path}")
    
    # 确定配置文件路径
    config_path = args.config
    if not config_path:
        # 如果没有指定配置文件，使用默认路径
        # 需要找到项目根目录
        # cli.py 位于: src/log_parser_agent/cli.py
        # 向上2级到项目根目录
        current_file = os.path.abspath(__file__)
        project_root = os.path.dirname(os.path.dirname(os.path.dirname(current_file)))
        default_config = os.path.join(project_root, "config", "llm_config.toml")
        if os.path.exists(default_config):
            config_path = default_config
        else:
            # 如果默认路径不存在，传 None 让 load_llm_config 自己处理
            config_path = None
    elif not os.path.isabs(config_path):
        # 如果是相对路径，转换为绝对路径（相对于项目根目录）
        current_file = os.path.abspath(__file__)
        project_root = os.path.dirname(os.path.dirname(os.path.dirname(current_file)))
        config_path = os.path.join(project_root, config_path)
    
    # 初始化 LLM
    try:
        base_llm = create_llm(config_path)
        if args.verbose:
            print("✓ LLM 初始化成功")
    except Exception as e:
        print(f"✗ LLM 初始化失败: {e}")
        sys.exit(1)
    
    # 初始化对话记录器
    conversation_logger = ConversationLogger()
    log_file_path = conversation_logger.get_log_file_path(args.input)
    if args.verbose:
        print(f"📝 [对话记录] 日志将保存到: {log_file_path}")
    
    # 为每个Agent创建带日志记录的LLM包装器
    analyzer_llm = LoggingLLMWrapper(base_llm, conversation_logger, "AnalyzerAgent")
    router_llm = LoggingLLMWrapper(base_llm, conversation_logger, "RouterAgent")
    tabular_llm = LoggingLLMWrapper(base_llm, conversation_logger, "TabularAgent")
    kv_llm = LoggingLLMWrapper(base_llm, conversation_logger, "KVAgent")
    description_llm = LoggingLLMWrapper(base_llm, conversation_logger, "DescriptionAgent")
    validator_llm = LoggingLLMWrapper(base_llm, conversation_logger, "ValidatorAgent")
    
    # 初始化记忆系统
    memory = None
    if args.memory_file:
        memory = ConversationMemory(args.memory_file)
        if args.verbose:
            print("✓ 记忆系统初始化成功")
    
    # 初始化 Agents（使用带日志记录的LLM）
    analyzer = AnalyzerAgent(analyzer_llm)
    router = RouterAgent(router_llm)
    tabular_agent = TabularAgent(tabular_llm, memory)
    kv_agent = KVAgent(kv_llm, memory)
    description_agent = DescriptionAgent(description_llm, memory)
    validator = ValidatorAgent(validator_llm)

    # 创建工作流
    workflow = create_workflow(
        analyzer, router, tabular_agent, kv_agent, description_agent, validator, memory,
        fast_mode=args.fast
    )
    
    # 初始化状态
    initial_state = AgentState(
        file_path=args.input,
        output_path=output_path,
        routing_result={},
        analysis_result={},
        generated_code="",
        validation_result={},
        validation_errors=[],
        previous_code="",
        partial_results={},
        messages=[],
        next_step="analyze",  # 从analyze开始
        regenerate_count=0,
    )
    
    # 执行工作流
    if args.verbose:
        print("\n" + "=" * 60)
        print("开始执行日志解析代码生成工作流")
        print("=" * 60 + "\n")
    
    try:
        # 设置递归限制和配置
        config = {
            "recursion_limit": 50,  # 增加递归限制
        }
        final_state = workflow.invoke(initial_state, config=config)
        
        # 保存记忆
        if memory:
            memory.save()
        
        # 保存对话记录
        if conversation_logger.conversations:
            conversation_logger.save(log_file_path)
            if args.verbose:
                print(f"📝 [对话记录] 已保存 {len(conversation_logger.conversations)} 条对话记录")
        
        # 输出结果
        if args.verbose:
            print("\n" + "=" * 60)
            print("工作流执行完成")
            print("=" * 60)
        
        if args.fast:
            # 快速模式：直接输出成功
            print(f"✓ 代码生成成功（快速模式）: {output_path}")
            if args.verbose:
                print("  注意: 快速模式跳过了验证阶段，建议手动检查生成的代码")
        else:
            # 标准模式：检查验证结果
            validation = final_state.get("validation_result", {})
            if validation.get("overall_valid", False):
                print(f"✓ 代码生成成功: {output_path}")
                if args.verbose:
                    print("\n验证报告:")
                    print(f"  语法验证: {'通过' if validation.get('syntax_valid') else '失败'}")
                    print(f"  结构检查: {'通过' if validation.get('valid') else '失败'}")
                    if validation.get("warnings"):
                        print(f"  警告: {validation['warnings']}")
            else:
                print(f"⚠ 代码已生成但存在警告: {output_path}")
                if args.verbose:
                    if validation.get("errors"):
                        print(f"  错误: {validation['errors']}")
                    if validation.get("warnings"):
                        print(f"  警告: {validation['warnings']}")
        
    except Exception as e:
        print(f"\n✗ 工作流执行失败: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

