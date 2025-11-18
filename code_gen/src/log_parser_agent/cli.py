"""
命令行入口点
"""
import argparse
import os
import sys
from pathlib import Path
from typing import Tuple, Optional

from .workflow import AgentState, create_workflow
from .core.llm_client import create_llm
from .core.agents import (
    AnalyzerAgent, TabularAgent, KVAgent, DescriptionAgent, ValidatorAgent
)
from .core.memory import ConversationMemory
from .core.tools.conversation_logger import ConversationLogger
from .core.tools.llm_wrapper import LoggingLLMWrapper
from .core.utils.path_utils import (
    find_next_version_path,
    get_converter_path,
    get_config_path,
    get_log_file_path
)
from .core.utils.logger import setup_logger, get_logger
import logging
from langchain_core.language_models import BaseChatModel


def parse_arguments() -> argparse.Namespace:
    """
    解析命令行参数
    
    Returns:
        解析后的参数对象
    """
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
    
    return args


def initialize_logging(verbose: bool, log_file: Optional[str] = None) -> None:
    """
    初始化日志系统
    
    Args:
        verbose: 是否启用详细输出
        log_file: 日志文件路径（可选）
    """
    log_level = logging.DEBUG if verbose else logging.INFO
    console_level = logging.DEBUG if verbose else logging.INFO
    
    setup_logger(
        name="log_parser_agent",
        log_file=log_file,
        log_level=log_level,
        console_level=console_level,
        file_level=logging.DEBUG
    )


def validate_input_file(input_file: str, logger: logging.Logger) -> None:
    """
    验证输入文件是否存在
    
    Args:
        input_file: 输入文件路径
        logger: logger实例
    
    Raises:
        SystemExit: 如果文件不存在
    """
    if not os.path.exists(input_file):
        logger.error(f"输入文件不存在: {input_file}")
        sys.exit(1)


def determine_output_path(input_file: str, output: Optional[str], logger: logging.Logger) -> str:
    """
    确定输出路径
    
    Args:
        input_file: 输入文件路径
        output: 用户指定的输出路径（可选）
        logger: logger实例
    
    Returns:
        输出路径
    """
    if output:
        original_path = output
        output_path = find_next_version_path(original_path)
        if output_path != original_path:
            logger.info(f"文件已存在，使用版本号: {output_path}")
    else:
        # 使用统一的路径工具
        output_path = get_converter_path(input_file)
        logger.info(f"输出路径自动设置为: {output_path}")
    
    return output_path


def initialize_components(
    config_path: Optional[str],
    input_file: str,
    memory_file: Optional[str],
    verbose: bool,
    logger: logging.Logger
) -> Tuple[
    BaseChatModel,
    ConversationLogger,
    Optional[ConversationMemory],
    AnalyzerAgent,
    TabularAgent,
    KVAgent,
    DescriptionAgent,
    ValidatorAgent
]:
    """
    初始化所有组件
    
    Args:
        config_path: 配置文件路径
        input_file: 输入文件路径
        memory_file: 记忆文件路径
        verbose: 是否启用详细输出
        logger: logger实例
    
    Returns:
        初始化后的组件元组
    """
    # 初始化 LLM
    try:
        config_file = str(get_config_path(config_path)) if config_path else None
        base_llm = create_llm(config_file)
        logger.info("LLM 初始化成功")
    except Exception as e:
        logger.error(f"LLM 初始化失败: {e}", exc_info=True)
        sys.exit(1)
    
    # 初始化对话记录器（路径将在创建运行目录后设置）
    conversation_logger = ConversationLogger()
    
    # 为每个Agent创建带日志记录的LLM包装器
    analyzer_llm = LoggingLLMWrapper(base_llm, conversation_logger, "AnalyzerAgent")
    tabular_llm = LoggingLLMWrapper(base_llm, conversation_logger, "TabularAgent")
    kv_llm = LoggingLLMWrapper(base_llm, conversation_logger, "KVAgent")
    description_llm = LoggingLLMWrapper(base_llm, conversation_logger, "DescriptionAgent")
    validator_llm = LoggingLLMWrapper(base_llm, conversation_logger, "ValidatorAgent")
    
    # 初始化记忆系统
    memory = None
    if memory_file:
        memory = ConversationMemory(memory_file)
        logger.info("记忆系统初始化成功")
    
    # 初始化 Agents（使用带日志记录的LLM）
    # AnalyzerAgent现在包含路由功能，不再需要独立的RouterAgent
    analyzer = AnalyzerAgent(analyzer_llm)
    tabular_agent = TabularAgent(tabular_llm, memory)
    kv_agent = KVAgent(kv_llm, memory)
    description_agent = DescriptionAgent(description_llm, memory)
    validator = ValidatorAgent(validator_llm)
    
    return (
        base_llm,
        conversation_logger,
        memory,
        analyzer,
        tabular_agent,
        kv_agent,
        description_agent,
        validator
    )


def execute_workflow(
    workflow,
    initial_state: AgentState,
    logger: logging.Logger
) -> AgentState:
    """
    执行工作流
    
    Args:
        workflow: 工作流实例
        initial_state: 初始状态
        logger: logger实例
    
    Returns:
        最终状态
    """
    logger.info("开始执行日志解析代码生成工作流")
    
    try:
        # 设置递归限制和配置
        config = {
            "recursion_limit": 50,  # 增加递归限制
        }
        final_state = workflow.invoke(initial_state, config=config)
        logger.info("工作流执行完成")
        return final_state
    except Exception as e:
        logger.error(f"工作流执行失败: {e}", exc_info=True)
        raise


def handle_results(
    final_state: AgentState,
    conversation_logger: ConversationLogger,
    memory: Optional[ConversationMemory],
    fast_mode: bool,
    verbose: bool,
    logger: logging.Logger
) -> None:
    """
    处理工作流结果
    
    Args:
        final_state: 最终状态
        conversation_logger: 对话记录器
        memory: 记忆系统（可选）
        fast_mode: 是否快速模式
        verbose: 是否详细输出
        logger: logger实例
    """
    from pathlib import Path
    
    # 保存记忆
    if memory:
        try:
            memory.save()
            logger.debug("记忆系统已保存")
        except Exception as e:
            logger.warning(f"保存记忆系统失败: {e}")
    
    # 保存对话记录到log目录
    log_dir = final_state.get("log_dir", "")
    if log_dir and conversation_logger.conversations:
        try:
            conversation_log_path = Path(log_dir) / "conversations.json"
            conversation_logger.save(str(conversation_log_path))
            logger.info(f"已保存 {len(conversation_logger.conversations)} 条对话记录到 {conversation_log_path}")
        except Exception as e:
            logger.error(f"保存对话记录失败: {e}", exc_info=True)
    
    # 输出结果
    output_path = final_state.get("output_path", "")
    
    if fast_mode:
        # 快速模式：直接输出成功
        logger.info(f"代码生成成功（快速模式）: {output_path}")
        if verbose:
            logger.info("注意: 快速模式跳过了验证阶段，建议手动检查生成的代码")
    else:
        # 标准模式：检查验证结果
        validation = final_state.get("validation_result", {})
        if validation.get("overall_valid", False):
            logger.info(f"代码生成成功: {output_path}")
            if verbose:
                logger.info("验证报告:")
                logger.info(f"  语法验证: {'通过' if validation.get('syntax_valid') else '失败'}")
                logger.info(f"  结构检查: {'通过' if validation.get('valid') else '失败'}")
                if validation.get("warnings"):
                    logger.warning(f"  警告: {validation['warnings']}")
        else:
            logger.warning(f"代码已生成但存在警告: {output_path}")
            if verbose:
                if validation.get("errors"):
                    logger.error(f"  错误: {validation['errors']}")
                if validation.get("warnings"):
                    logger.warning(f"  警告: {validation['warnings']}")


def main():
    """主函数"""
    import logging
    
    # 解析参数
    args = parse_arguments()
    
    # 初始化日志系统（先使用基本配置，后续会根据verbose调整）
    logger = setup_logger(
        name="log_parser_agent",
        log_level=logging.DEBUG if args.verbose else logging.INFO,
        console_level=logging.DEBUG if args.verbose else logging.INFO
    )
    
    # 验证输入文件
    validate_input_file(args.input, logger)
    
    # 确定输出路径
    output_path = determine_output_path(args.input, args.output, logger)
    
    # 确定配置文件路径
    config_path = None
    if args.config:
        try:
            config_path = str(get_config_path(args.config))
        except FileNotFoundError:
            logger.warning(f"指定的配置文件不存在: {args.config}，将使用默认配置")
            config_path = None
    
    # 初始化组件
    (
        base_llm,
        conversation_logger,
        memory,
        analyzer,
        tabular_agent,
        kv_agent,
        description_agent,
        validator
    ) = initialize_components(
        config_path,
        args.input,
        args.memory_file,
        args.verbose,
        logger
    )
    
    # 创建工作流（AnalyzerAgent已包含路由功能，不再需要RouterAgent）
    workflow = create_workflow(
        analyzer, tabular_agent, kv_agent, description_agent, validator, memory,
        fast_mode=args.fast
    )
    
    # 创建运行目录（每次运行创建唯一文件夹）
    from datetime import datetime
    from pathlib import Path
    from .core.utils.path_utils import get_project_root
    
    project_root = get_project_root()
    
    # 创建tmp目录（用于保存生成的代码）
    tmp_base_dir = project_root / "converters" / "tmp"
    tmp_base_dir.mkdir(parents=True, exist_ok=True)
    
    # 创建log目录（用于保存agent输入输出JSON）
    log_base_dir = project_root / "log"
    log_base_dir.mkdir(parents=True, exist_ok=True)
    
    # 创建运行目录：使用timestamp和文件名
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    input_filename = Path(args.input).stem
    run_id = f"run_{timestamp}_{input_filename}"
    
    tmp_dir = tmp_base_dir / run_id
    tmp_dir.mkdir(parents=True, exist_ok=True)
    
    log_dir = log_base_dir / run_id
    log_dir.mkdir(parents=True, exist_ok=True)
    
    logger.info(f"📁 [运行目录] 创建tmp目录: {tmp_dir}")
    logger.info(f"📁 [运行目录] 创建log目录: {log_dir}")
    
    # 设置对话记录保存路径（保存到log目录）
    conversation_log_file = log_dir / "conversations.json"
    logger.info(f"📝 [对话记录] 对话记录将保存到: {conversation_log_file}")
    
    # 初始化状态（新架构：块拆分）
    initial_state = AgentState(
        file_path=args.input,
        output_path=output_path,
        tmp_dir=str(tmp_dir),  # 临时代码目录路径
        log_dir=str(log_dir),  # 日志目录路径
        analysis_result={},
        blocks=[],  # 块列表
        blocks_json_path="",  # blocks JSON文件路径（在split_blocks_node中设置）
        grouped_blocks={},  # 按类型分组的块
        generated_scripts={},  # 生成的脚本路径
        merged_code="",  # 合并后的脚本
        generated_code="",  # 兼容旧版本
        validation_result={},
        validation_errors=[],
        previous_code="",
        partial_results={},
        messages=[],
        next_step="analyze",  # 从analyze开始
        regenerate_count=0,
    )
    
    # 执行工作流
    try:
        final_state = execute_workflow(workflow, initial_state, logger)
        
        # 处理结果
        handle_results(
            final_state,
            conversation_logger,
            memory,
            args.fast,
            args.verbose,
            logger
        )
        
    except Exception as e:
        logger.error(f"工作流执行失败: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

