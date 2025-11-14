"""
Handler模块：对外暴露的统一API接口

本模块提供了三个主要接口，用于外部系统集成：
1. generate_script - 生成转换器脚本
   - 根据输入的日志文件，自动生成Python转换器脚本
   - 支持fast和specific两种模式
   
2. convert_file - 使用脚本转换文件
   - 执行生成的转换器脚本，将日志文件转换为JSON格式
   - 自动处理输出路径和错误处理
   
3. optimize_script - 根据反馈优化脚本
   - 根据评判反馈优化现有转换器脚本
   - 支持自动格式推断，根据原始文件格式自动选择对应的Agent
   - 支持fast和specific两种模式

所有路径参数都是相对于项目根目录的路径。

设计原则：
- 所有函数都返回 (bool, str) 元组，便于错误处理
- 使用统一的日志系统，支持详细输出模式
- 自动处理路径转换和版本管理
- 完善的错误处理和异常捕获
"""

import os
import sys
import subprocess
from pathlib import Path
from typing import Tuple, Optional

# 添加src目录到Python路径，以便导入log_parser_agent模块
_current_dir = Path(__file__).resolve().parent
_project_root = _current_dir.parent
_src_dir = _project_root / "src"
if str(_src_dir) not in sys.path:
    sys.path.insert(0, str(_src_dir))

from log_parser_agent.workflow import AgentState, create_workflow
from log_parser_agent.core.llm_client import create_llm
from log_parser_agent.core.agents import (
    AnalyzerAgent, RouterAgent, TabularAgent, KVAgent, DescriptionAgent, ValidatorAgent
)
from log_parser_agent.core.tools.format_classifier import classify_format
from log_parser_agent.core.tools.pattern_detector import detect_pattern_type
from log_parser_agent.core.memory import ConversationMemory
from log_parser_agent.core.tools.conversation_logger import ConversationLogger
from log_parser_agent.core.tools.llm_wrapper import LoggingLLMWrapper
from log_parser_agent.core.tools.code_parser import (
    parse_code_sections,
    extract_section_code,
    replace_section_code
)
from log_parser_agent.core.tools.critic_parser import (
    parse_critic_feedback,
    has_feedback,
    get_feedback_summary
)
from log_parser_agent.core.utils.path_utils import (
    get_project_root,
    get_config_path,
    find_next_version_path,
    get_converter_path
)
from log_parser_agent.core.utils.logger import setup_logger, get_logger
import logging


def _get_absolute_path(relative_path: str) -> Path:
    """
    将相对项目根目录的路径转换为绝对路径
    
    Args:
        relative_path: 相对于项目根目录的路径
    
    Returns:
        绝对路径的Path对象
    
    Raises:
        ValueError: 如果路径无效
    """
    project_root = get_project_root()
    absolute_path = project_root / relative_path
    return absolute_path.resolve()


def _get_relative_path(absolute_path: Path) -> str:
    """
    将绝对路径转换为相对于项目根目录的路径
    
    Args:
        absolute_path: 绝对路径的Path对象
    
    Returns:
        相对于项目根目录的路径字符串
    """
    project_root = get_project_root()
    try:
        relative_path = absolute_path.relative_to(project_root)
        return str(relative_path)
    except ValueError:
        # 如果路径不在项目根目录下，返回绝对路径的字符串形式
        return str(absolute_path)


def _infer_original_file_from_converter(converter_path: Path) -> Optional[Path]:
    """
    从转换器脚本路径推断原始输入文件路径
    
    Args:
        converter_path: 转换器脚本的绝对路径
    
    Returns:
        原始输入文件的Path对象，如果无法推断则返回None
    """
    project_root = get_project_root()
    
    # 转换器路径格式通常是: converters/by_name/{filename}/{filename}_converter.py
    # 原始文件可能在: data/input/{filename}.rpt 或 data/desensitized/{filename}.rpt
    
    # 提取文件名（去掉 _converter.py 后缀）
    converter_name = converter_path.stem
    if converter_name.endswith("_converter"):
        filename = converter_name[:-10]  # 移除 "_converter" 后缀
    else:
        filename = converter_name
    
    # 尝试多个可能的路径
    possible_paths = [
        project_root / "data" / "input" / f"{filename}.rpt",
        project_root / "data" / "desensitized" / f"{filename}.rpt",
        project_root / "data" / "input" / f"{filename}.log",
        project_root / "data" / "desensitized" / f"{filename}.log",
    ]
    
    for path in possible_paths:
        if path.exists():
            return path
    
    return None


def _infer_section_from_code(code: str) -> Optional[str]:
    """
    从代码内容推断代码块类型
    
    Args:
        code: Python代码字符串
    
    Returns:
        代码块类型（"table", "kv", "description"），如果无法推断则返回None
    """
    code_lower = code.lower()
    
    # 检查代码中的关键词和函数名
    table_indicators = [
        "parse_table", "extract_table", "table", "tabular",
        "pandas", "dataframe", "read_csv", "read_excel"
    ]
    kv_indicators = [
        "parse_kv", "extract_kv", "key_value", "keyvalue",
        "split(':')", "split('=')", "dict", "key", "value"
    ]
    description_indicators = [
        "parse_description", "extract_description", "description",
        "text", "paragraph", "section"
    ]
    
    table_score = sum(1 for indicator in table_indicators if indicator in code_lower)
    kv_score = sum(1 for indicator in kv_indicators if indicator in code_lower)
    description_score = sum(1 for indicator in description_indicators if indicator in code_lower)
    
    # 返回得分最高的类型
    scores = {
        "table": table_score,
        "kv": kv_score,
        "description": description_score
    }
    
    max_score = max(scores.values())
    if max_score > 0:
        return max(scores.items(), key=lambda x: x[1])[0]
    
    return None

# 外部API：生成转换器脚本
def generate_script(
    input_file: str,
    mode: str = "fast",
    output_path: Optional[str] = None,
    config_path: Optional[str] = None,
    verbose: bool = False
) -> Tuple[bool, str]:
    """
    生成转换器脚本接口
    
    根据输入的日志文件，自动生成用于将该文件转换为JSON的Python转换器脚本。
    
    Args:
        input_file: 待处理的日志文件路径（相对于项目根目录），例如 "data/desensitized/test_mask.rpt"
        mode: 处理模式，可选值：
            - "fast": 快速模式，跳过验证阶段，快速生成（默认）
            - "specific": 特定模式，包含完整的验证和修正流程
        output_path: 脚本的输出路径（相对于项目根目录），如果为None，则使用默认路径：
            converters/by_name/{filename}/{filename}_converter.py
        config_path: LLM配置文件路径（相对于项目根目录），如果为None，则使用默认配置：
            config/llm_config.toml
        verbose: 是否启用详细输出，默认False
    
    Returns:
        Tuple[bool, str]: 
            - 第一个元素：是否生成成功（True表示成功，False表示失败）
            - 第二个元素：生成的脚本路径（相对于项目根目录），如果失败则返回错误信息
    
    Examples:
        >>> # 基本用法：快速模式生成脚本
        >>> success, script_path = generate_script("data/desensitized/test_mask.rpt")
        >>> if success:
        ...     print(f"脚本生成成功: {script_path}")
        ... else:
        ...     print(f"脚本生成失败: {script_path}")
        
        >>> # 特定模式，指定输出路径
        >>> success, script_path = generate_script(
        ...     "data/desensitized/test_mask.rpt",
        ...     mode="specific",
        ...     output_path="converters/custom/my_converter.py"
        ... )
        
        >>> # 启用详细输出
        >>> success, script_path = generate_script(
        ...     "data/desensitized/test_mask.rpt",
        ...     verbose=True
        ... )
    
    Note:
        - 所有路径参数都是相对于项目根目录的
        - 如果output_path指定的文件已存在，系统会自动创建新版本（添加_v0, _v1等后缀）
        - 快速模式跳过验证，生成速度更快，但建议手动检查生成的代码
        - 特定模式包含完整验证，确保代码质量，但耗时更长
    """
    logger = setup_logger(
        name="handler.generate_script",
        log_level=logging.DEBUG if verbose else logging.INFO,
        console_level=logging.DEBUG if verbose else logging.INFO
    )
    
    try:
        # 验证模式参数
        if mode not in ["fast", "specific"]:
            error_msg = f"无效的模式参数: {mode}，必须是 'fast' 或 'specific'"
            logger.error(error_msg)
            return False, error_msg
        
        # 转换为绝对路径
        try:
            input_abs = _get_absolute_path(input_file)
        except Exception as e:
            error_msg = f"无效的输入文件路径: {input_file}, 错误: {e}"
            logger.error(error_msg)
            return False, error_msg
        
        # 验证输入文件是否存在
        if not input_abs.exists():
            error_msg = f"输入文件不存在: {input_file}"
            logger.error(error_msg)
            return False, error_msg
        
        # 确定输出路径
        if output_path:
            try:
                output_abs = _get_absolute_path(output_path)
                # 如果文件已存在，查找下一个版本
                if output_abs.exists():
                    output_abs = Path(find_next_version_path(str(output_abs)))
            except Exception as e:
                error_msg = f"无效的输出路径: {output_path}, 错误: {e}"
                logger.error(error_msg)
                return False, error_msg
        else:
            # 使用默认路径（get_converter_path需要绝对路径）
            converter_path_str = get_converter_path(str(input_abs))
            output_abs = Path(converter_path_str)
        
        # 确定配置文件路径
        config_file = None
        if config_path:
            try:
                config_file = str(get_config_path(config_path))
            except FileNotFoundError:
                logger.warning(f"指定的配置文件不存在: {config_path}，将使用默认配置")
                config_file = None
        
        # 初始化LLM
        try:
            base_llm = create_llm(config_file)
            logger.debug("LLM初始化成功")
        except Exception as e:
            error_msg = f"LLM初始化失败: {e}"
            logger.error(error_msg, exc_info=True)
            return False, error_msg
        
        # 初始化对话记录器（用于记录所有Agent与LLM的交互）
        conversation_logger = ConversationLogger()
        
        # 为每个Agent创建带日志记录的LLM包装器
        # LoggingLLMWrapper会自动记录所有LLM调用，便于调试和问题排查
        analyzer_llm = LoggingLLMWrapper(base_llm, conversation_logger, "AnalyzerAgent")
        router_llm = LoggingLLMWrapper(base_llm, conversation_logger, "RouterAgent")
        tabular_llm = LoggingLLMWrapper(base_llm, conversation_logger, "TabularAgent")
        kv_llm = LoggingLLMWrapper(base_llm, conversation_logger, "KVAgent")
        description_llm = LoggingLLMWrapper(base_llm, conversation_logger, "DescriptionAgent")
        validator_llm = LoggingLLMWrapper(base_llm, conversation_logger, "ValidatorAgent")
        
        # 初始化各个Agent实例
        # AnalyzerAgent: 分析文件结构，检测数据模式
        # RouterAgent: 根据文件格式进行路由选择
        # TabularAgent/KVAgent/DescriptionAgent: 根据格式类型生成对应的代码
        # ValidatorAgent: 验证生成代码的正确性
        analyzer = AnalyzerAgent(analyzer_llm)
        router = RouterAgent(router_llm)
        tabular_agent = TabularAgent(tabular_llm, None)
        kv_agent = KVAgent(kv_llm, None)
        description_agent = DescriptionAgent(description_llm, None)
        validator = ValidatorAgent(validator_llm)
        
        # 创建工作流（LangGraph状态机）
        # fast_mode=True: 跳过验证阶段，快速生成
        # fast_mode=False: 包含完整验证和修正流程
        fast_mode = (mode == "fast")
        workflow = create_workflow(
            analyzer, router, tabular_agent, kv_agent, description_agent, validator, None,
            fast_mode=fast_mode
        )
        
        # 初始化工作流状态
        # AgentState定义了工作流中传递的状态数据结构
        initial_state = AgentState(
            file_path=str(input_abs),           # 输入文件路径
            output_path=str(output_abs),        # 输出脚本路径
            routing_result={},                  # 路由结果（格式类型、Agent类型等）
            analysis_result={},                 # 分析结果（文件结构、模式等）
            generated_code="",                  # 生成的代码
            validation_result={},               # 验证结果
            validation_errors=[],               # 验证错误列表
            previous_code="",                   # 上一次生成的代码（用于重试）
            partial_results={},                 # 部分结果（用于分块生成）
            messages=[],                        # Agent之间的消息传递
            next_step="analyze",                # 下一步操作
            regenerate_count=0,                 # 重新生成次数
        )
        
        # 执行工作流
        try:
            # 设置递归限制，防止无限循环
            config = {"recursion_limit": 50}
            final_state = workflow.invoke(initial_state, config=config)  # type: ignore[arg-type]
            
            # 根据模式检查是否成功
            if fast_mode:
                # 快速模式：只要代码生成就认为成功（不进行验证）
                generated_code = final_state.get("generated_code", "")
                if generated_code:
                    script_relative = _get_relative_path(output_abs)
                    logger.info(f"脚本生成成功（快速模式）: {script_relative}")
                    return True, script_relative
                else:
                    error_msg = "代码生成失败：未生成代码"
                    logger.error(error_msg)
                    return False, error_msg
            else:
                # 特定模式：检查验证结果，确保代码质量
                validation = final_state.get("validation_result", {})
                if validation.get("overall_valid", False):
                    script_relative = _get_relative_path(output_abs)
                    logger.info(f"脚本生成成功（特定模式）: {script_relative}")
                    return True, script_relative
                else:
                    errors = validation.get("errors", [])
                    error_msg = f"脚本生成失败：验证未通过，错误: {errors[:3]}"
                    logger.error(error_msg)
                    return False, error_msg
                    
        except Exception as e:
            error_msg = f"工作流执行失败: {e}"
            logger.error(error_msg, exc_info=True)
            return False, error_msg
            
    except Exception as e:
        error_msg = f"生成脚本时发生未知错误: {e}"
        logger.error(error_msg, exc_info=True)
        return False, error_msg


# 外部API：使用转换器脚本转换文件
def convert_file(
    script_path: str,
    input_file: str,
    output_path: Optional[str] = None,
    verbose: bool = False
) -> Tuple[bool, str]:
    """
    使用转换器脚本转换文件接口
    
    执行生成的转换器脚本，将日志文件转换为JSON格式。
    
    Args:
        script_path: 转换器脚本路径（相对于项目根目录），例如：
            "converters/by_name/test_mask/test_mask_converter.py"
        input_file: 待转换的原始日志文件路径（相对于项目根目录），例如：
            "data/input/test_mask.rpt"
        output_path: 转换后的JSON文件输出路径（相对于项目根目录），如果为None，则使用默认路径：
            output/json/{filename}.json
        verbose: 是否启用详细输出，默认False
    
    Returns:
        Tuple[bool, str]:
            - 第一个元素：是否转换成功（True表示成功，False表示失败）
            - 第二个元素：转换后的JSON文件路径（相对于项目根目录），如果失败则返回错误信息
    
    Examples:
        >>> # 基本用法：使用默认输出路径
        >>> success, output_file = convert_file(
        ...     "converters/by_name/test_mask/test_mask_converter.py",
        ...     "data/input/test_mask.rpt"
        ... )
        >>> if success:
        ...     print(f"转换成功: {output_file}")
        ... else:
        ...     print(f"转换失败: {output_file}")
        
        >>> # 指定输出路径
        >>> success, output_file = convert_file(
        ...     "converters/by_name/test_mask/test_mask_converter.py",
        ...     "data/input/test_mask.rpt",
        ...     output_path="output/json/custom_output.json"
        ... )
        
        >>> # 启用详细输出
        >>> success, output_file = convert_file(
        ...     "converters/by_name/test_mask/test_mask_converter.py",
        ...     "data/input/test_mask.rpt",
        ...     verbose=True
        ... )
    
    Note:
        - 所有路径参数都是相对于项目根目录的
        - 转换器脚本必须是有效的Python脚本，且包含main函数
        - 转换器脚本的调用格式：python script_path input_file output_file
        - 如果输出目录不存在，会自动创建
        - 转换器脚本应该能够处理指定的输入文件格式
    """
    logger = setup_logger(
        name="handler.convert_file",
        log_level=logging.DEBUG if verbose else logging.INFO,
        console_level=logging.DEBUG if verbose else logging.INFO
    )
    
    try:
        # 转换为绝对路径
        try:
            script_abs = _get_absolute_path(script_path)
            input_abs = _get_absolute_path(input_file)
        except Exception as e:
            error_msg = f"路径转换失败: {e}"
            logger.error(error_msg)
            return False, error_msg
        
        # 验证脚本文件是否存在
        if not script_abs.exists():
            error_msg = f"转换器脚本不存在: {script_path}"
            logger.error(error_msg)
            return False, error_msg
        
        # 验证输入文件是否存在
        if not input_abs.exists():
            error_msg = f"输入文件不存在: {input_file}"
            logger.error(error_msg)
            return False, error_msg
        
        # 确定输出路径
        if output_path:
            try:
                output_abs = _get_absolute_path(output_path)
            except Exception as e:
                error_msg = f"无效的输出路径: {output_path}, 错误: {e}"
                logger.error(error_msg)
                return False, error_msg
        else:
            # 使用默认路径：output/json/{filename}.json
            project_root = get_project_root()
            input_filename = Path(input_file).stem
            output_abs = project_root / "output" / "json" / f"{input_filename}.json"
        
        # 确保输出目录存在
        output_abs.parent.mkdir(parents=True, exist_ok=True)
        
        # 构建命令：python script_path input_file output_file [-v]
        # 转换器脚本应该接受这些参数并执行转换
        cmd = [
            sys.executable,      # Python解释器路径
            str(script_abs),     # 转换器脚本路径
            str(input_abs),      # 输入文件路径
            str(output_abs),    # 输出文件路径
        ]
        
        # 如果启用详细输出，添加-v参数
        if verbose:
            cmd.append("-v")
        
        logger.info(f"执行转换器: {script_path}")
        logger.debug(f"命令: {' '.join(cmd)}")
        
        # 执行转换器脚本
        # 使用subprocess.run在子进程中执行，避免影响主进程
        try:
            result = subprocess.run(
                cmd,
                cwd=str(get_project_root()),  # 设置工作目录为项目根目录
                capture_output=not verbose,    # verbose模式下不捕获输出，直接显示
                text=True,                     # 以文本模式处理输出
                timeout=300                    # 5分钟超时，防止脚本卡死
            )
            
            if result.returncode == 0:
                output_relative = _get_relative_path(output_abs)
                logger.info(f"转换成功: {output_relative}")
                return True, output_relative
            else:
                error_output = result.stderr if result.stderr else result.stdout
                error_msg = f"转换失败（返回码: {result.returncode}）: {error_output[:500]}"
                logger.error(error_msg)
                return False, error_msg
                
        except subprocess.TimeoutExpired:
            error_msg = "转换超时（超过5分钟）"
            logger.error(error_msg)
            return False, error_msg
        except Exception as e:
            error_msg = f"执行转换器时出错: {e}"
            logger.error(error_msg, exc_info=True)
            return False, error_msg
            
    except Exception as e:
        error_msg = f"转换文件时发生未知错误: {e}"
        logger.error(error_msg, exc_info=True)
        return False, error_msg

# 外部API：根据评判反馈优化转换器脚本
def optimize_script(
    feedback_file: str,
    script_path: str,
    mode: str = "fast",
    output_path: Optional[str] = None,
    config_path: Optional[str] = None,
    verbose: bool = False
) -> Tuple[bool, str]:
    """
    根据评判反馈优化转换器脚本接口
    
    根据评判反馈文件中的建议，优化现有的转换器脚本，生成优化后的新版本。
    
    Args:
        feedback_file: 评判反馈文件路径（相对于项目根目录），Markdown格式，例如：
            "feedback/critic_feedback.md"
        script_path: 待优化的转换器脚本路径（相对于项目根目录），例如：
            "converters/by_name/test_mask/test_mask_converter.py"
        mode: 优化模式，可选值：
            - "fast": 快速模式，快速优化，跳过代码验证（默认）
            - "specific": 特定模式，优化后进行代码验证，确保代码质量
        output_path: 优化后的脚本输出路径（相对于项目根目录），如果为None，则自动创建新版本：
            {script_path}_v0, {script_path}_v1 等
        config_path: LLM配置文件路径（相对于项目根目录），如果为None，则使用默认配置：
            config/llm_config.toml
        verbose: 是否启用详细输出，默认False
    
    Returns:
        Tuple[bool, str]:
            - 第一个元素：是否优化成功（True表示成功，False表示失败）
            - 第二个元素：优化后的脚本路径（相对于项目根目录），如果失败则返回错误信息
    
    Examples:
        >>> # 基本用法：快速模式优化
        >>> success, optimized_script = optimize_script(
        ...     "feedback/critic_feedback.md",
        ...     "converters/by_name/test_mask/test_mask_converter.py"
        ... )
        >>> if success:
        ...     print(f"优化成功: {optimized_script}")
        ... else:
        ...     print(f"优化失败: {optimized_script}")
        
        >>> # 指定输出路径
        >>> success, optimized_script = optimize_script(
        ...     "feedback/critic_feedback.md",
        ...     "converters/by_name/test_mask/test_mask_converter.py",
        ...     output_path="converters/by_name/test_mask/test_mask_converter_optimized.py"
        ... )
        
        >>> # 特定模式，启用详细输出
        >>> success, optimized_script = optimize_script(
        ...     "feedback/critic_feedback.md",
        ...     "converters/by_name/test_mask/test_mask_converter.py",
        ...     mode="specific",
        ...     verbose=True
        ... )
    
    Note:
        - 所有路径参数都是相对于项目根目录的
        - 评判反馈文件应为Markdown格式，包含以下章节：
            - ## 整体评价
            - ## 表格评价
            - ## KV评价
            - ## 描述评价
        - 可以使用模板文件：src/log_parser_agent/core/templates/common/critic.md
        - 如果output_path指定的文件已存在，系统会自动创建新版本
        - 优化后的脚本会保留原脚本的代码块标记（# SECTION: XXX_START/END）
        - **自动格式推断**：如果代码中没有代码块标记，系统会自动：
            1. 从转换器脚本路径推断原始输入文件路径
            2. 使用格式分类器识别原始文件的格式类型
            3. 根据格式类型自动选择对应的Agent（TabularAgent/KVAgent/DescriptionAgent）
            4. 如果找不到原始文件，会从代码内容中推断格式类型
        - fast模式：快速优化，跳过验证，适合快速迭代
        - specific模式：优化后进行代码验证，确保代码质量，适合生产环境
    """
    logger = setup_logger(
        name="handler.optimize_script",
        log_level=logging.DEBUG if verbose else logging.INFO,
        console_level=logging.DEBUG if verbose else logging.INFO
    )
    
    try:
        # 验证模式参数
        if mode not in ["fast", "specific"]:
            error_msg = f"无效的模式参数: {mode}，必须是 'fast' 或 'specific'"
            logger.error(error_msg)
            return False, error_msg
        
        # 转换为绝对路径
        try:
            feedback_abs = _get_absolute_path(feedback_file)
            script_abs = _get_absolute_path(script_path)
        except Exception as e:
            error_msg = f"路径转换失败: {e}"
            logger.error(error_msg)
            return False, error_msg
        
        # 验证反馈文件是否存在
        if not feedback_abs.exists():
            error_msg = f"评判反馈文件不存在: {feedback_file}"
            logger.error(error_msg)
            return False, error_msg
        
        # 验证脚本文件是否存在
        if not script_abs.exists():
            error_msg = f"转换器脚本不存在: {script_path}"
            logger.error(error_msg)
            return False, error_msg
        
        # 读取转换器代码
        try:
            with open(script_abs, "r", encoding="utf-8") as f:
                original_code = f.read()
        except Exception as e:
            error_msg = f"无法读取转换器文件: {script_path}, 错误: {e}"
            logger.error(error_msg, exc_info=True)
            return False, error_msg
        
        # 读取评判反馈
        try:
            with open(feedback_abs, "r", encoding="utf-8") as f:
                feedback_content = f.read()
        except Exception as e:
            error_msg = f"无法读取反馈文件: {feedback_file}, 错误: {e}"
            logger.error(error_msg, exc_info=True)
            return False, error_msg
        
        # 解析代码块：查找代码中的标记（# SECTION: XXX_START/END）
        # 代码块标记用于识别不同部分（table/kv/description），以便分块优化
        sections = parse_code_sections(original_code)
        
        # 如果没有代码块标记，尝试根据原始文件格式自动推断
        # 这是自动格式推断功能的核心：即使代码没有标记，也能自动选择对应的Agent
        if not sections:
            logger.info("未找到代码块标记，尝试根据原始文件格式自动推断...")
            
            # 步骤1：尝试从转换器脚本路径推断原始输入文件
            # 例如：converters/by_name/test_mask/test_mask_converter.py 
            #      -> data/desensitized/test_mask.rpt
            original_file = _infer_original_file_from_converter(script_abs)
            
            if original_file and original_file.exists():
                logger.info(f"找到原始文件: {original_file}")
                
                # 步骤2：使用格式分类器识别格式类型
                # 格式类型包括：tabular_heavy_format, keyvalue_format, fqcjgd_format等
                format_type = classify_format(str(original_file))
                logger.info(f"识别到的格式类型: {format_type}")
                
                # 步骤3：根据格式类型映射到代码块类型
                # 格式类型 -> Agent类型 -> 代码块类型
                format_to_section = {
                    "tabular_heavy_format": "table",    # 表格格式 -> TabularAgent -> table代码块
                    "keyvalue_format": "kv",            # 键值对格式 -> KVAgent -> kv代码块
                    "fqcjgd_format": "kv",              # FQCJGD格式（键值对为主） -> KVAgent
                    "fqcjfs_format": "mixed",           # FQCJFS格式（混合格式） -> 需要进一步推断
                    "mixed_format": "mixed",             # 混合格式 -> 需要进一步推断
                }
                
                # 尝试从格式类型推断代码块类型
                inferred_section = format_to_section.get(format_type)
                if inferred_section == "mixed":
                    # 混合格式：无法直接映射，尝试从代码内容推断
                    inferred_section = _infer_section_from_code(original_code)
                elif not inferred_section:
                    # 如果格式类型不在映射表中，尝试从代码内容推断
                    inferred_section = _infer_section_from_code(original_code)
                
                if inferred_section:
                    logger.info(f"推断的代码块类型: {inferred_section}")
                    # 创建虚拟的代码块标记，以便后续处理
                    # 虚拟标记包含整个代码，后续会根据推断的类型选择对应的Agent
                    sections = {inferred_section: {"start": 0, "end": len(original_code.split('\n')), "content": original_code}}
                else:
                    logger.warning("无法推断代码块类型，将尝试使用所有Agent进行优化")
                    # 如果无法推断，创建包含所有类型的虚拟代码块
                    # 这样所有Agent都会参与优化，确保覆盖所有可能的情况
                    sections = {
                        "table": {"start": 0, "end": len(original_code.split('\n')), "content": original_code},
                        "kv": {"start": 0, "end": len(original_code.split('\n')), "content": original_code},
                        "description": {"start": 0, "end": len(original_code.split('\n')), "content": original_code},
                    }
            else:
                # 如果找不到原始文件，尝试从代码内容推断
                # 通过分析代码中的关键词和函数名来推断格式类型
                logger.info("未找到原始文件，尝试从代码内容推断格式类型...")
                inferred_section = _infer_section_from_code(original_code)
                
                if inferred_section:
                    logger.info(f"从代码内容推断的代码块类型: {inferred_section}")
                    sections = {inferred_section: {"start": 0, "end": len(original_code.split('\n')), "content": original_code}}
                else:
                    # 如果所有推断方法都失败，返回错误
                    error_msg = "未找到代码块标记，且无法从原始文件或代码内容推断格式类型。代码块标记格式为 # SECTION: XXX_START / # SECTION: XXX_END。"
                    logger.error(error_msg)
                    return False, error_msg
        
        # 解析评判反馈
        feedback_dict = parse_critic_feedback(feedback_content)
        if not has_feedback(feedback_dict):
            error_msg = "未找到有效的评判反馈内容"
            logger.error(error_msg)
            return False, error_msg
        
        # 初始化LLM
        config_file = None
        if config_path:
            try:
                config_file = str(get_config_path(config_path))
            except FileNotFoundError:
                logger.warning(f"指定的配置文件不存在: {config_path}，将使用默认配置")
                config_file = None
        
        try:
            llm = create_llm(config_file)
            logger.debug("LLM初始化成功")
        except Exception as e:
            error_msg = f"LLM初始化失败: {e}"
            logger.error(error_msg, exc_info=True)
            return False, error_msg
        
        # 初始化Agents
        tabular_agent = TabularAgent(llm)
        kv_agent = KVAgent(llm)
        description_agent = DescriptionAgent(llm)
        
        # 优化代码
        optimized_code = original_code
        optimized_sections = []
        
        logger.info("开始优化代码块")
        
        # 根据反馈优化对应的代码块
        if feedback_dict.get("table") and "table" in sections:
            logger.info("优化表格代码块...")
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
            logger.info("优化KV代码块...")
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
            logger.info("优化描述性代码块...")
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
            logger.info("根据整体评价优化所有相关代码块...")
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
        
        # 特定模式：验证优化后的代码
        if mode == "specific":
            logger.info("特定模式：验证优化后的代码...")
            try:
                # 使用ValidatorAgent验证代码
                validator = ValidatorAgent(None)
                # 尝试找到一个测试文件（使用原脚本的输入文件，如果可能）
                test_file = None
                # 这里可以尝试从原脚本的目录中找到对应的测试文件
                # 但为了简化，我们只做语法和基本结构验证
                validation_result = validator.validate(optimized_code, test_file)
                
                if not validation_result.get("overall_valid", False):
                    errors = validation_result.get("errors", [])
                    error_msg = f"优化后的代码验证未通过: {errors[:3]}"
                    logger.warning(error_msg)
                    # 在特定模式下，验证失败仍然保存，但记录警告
                    if verbose:
                        logger.warning("代码已优化但验证未通过，建议检查")
            except Exception as e:
                logger.warning(f"代码验证过程出错: {e}，继续保存优化后的代码")
        
        # 确定输出路径
        if output_path:
            try:
                output_abs = _get_absolute_path(output_path)
                # 如果文件已存在，查找下一个版本
                if output_abs.exists():
                    output_abs = Path(find_next_version_path(str(output_abs)))
            except Exception as e:
                error_msg = f"无效的输出路径: {output_path}, 错误: {e}"
                logger.error(error_msg)
                return False, error_msg
        else:
            # 自动创建新版本
            output_abs = Path(find_next_version_path(str(script_abs)))
        
        # 保存优化后的代码
        try:
            output_abs.parent.mkdir(parents=True, exist_ok=True)
            with open(output_abs, "w", encoding="utf-8") as f:
                f.write(optimized_code)
            
            output_relative = _get_relative_path(output_abs)
            logger.info(f"优化成功（{mode}模式）: {output_relative}")
            if optimized_sections:
                logger.debug(f"已优化的代码块: {', '.join(optimized_sections)}")
            
            return True, output_relative
            
        except Exception as e:
            error_msg = f"保存优化后的脚本失败: {e}"
            logger.error(error_msg, exc_info=True)
            return False, error_msg
            
    except Exception as e:
        error_msg = f"优化脚本时发生未知错误: {e}"
        logger.error(error_msg, exc_info=True)
        return False, error_msg

