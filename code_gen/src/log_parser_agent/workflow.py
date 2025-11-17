"""
LangGraph 工作流定义 - 简化架构（Analyzer和Router合并）
"""
import os
from typing import TypedDict, Annotated, Literal, Optional
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage, HumanMessage

from .core.agents import AnalyzerAgent, TabularAgent, KVAgent, DescriptionAgent, ValidatorAgent
from .core.memory import ConversationMemory
from .core.utils.logger import get_logger

logger = get_logger(__name__)


class AgentState(TypedDict):
    """Agent 状态定义 - 块拆分架构"""
    file_path: str
    output_path: str
    analysis_result: dict  # 分析结果（包含routing信息）
    blocks: list  # 块列表
    grouped_blocks: dict  # 按类型分组的块 {blockType: [blocks]}
    generated_scripts: dict  # 生成的脚本路径 {blockType: script_path}
    merged_code: str  # 合并后的脚本
    generated_code: str  # 兼容旧版本（指向merged_code）
    validation_result: dict
    validation_errors: list  # 验证错误列表
    previous_code: str  # 上一次生成的代码（用于修正）
    partial_results: dict  # 部分成功的结果
    messages: Annotated[list[BaseMessage], add_messages]
    next_step: Literal["analyze", "split_blocks", "group_blocks", "generate", "merge", "validate", "finalize"]
    regenerate_count: int


def create_workflow(
    analyzer: AnalyzerAgent,
    tabular_agent: TabularAgent,
    kv_agent: KVAgent,
    description_agent: DescriptionAgent,
    validator: ValidatorAgent,
    memory: Optional[ConversationMemory] = None,
    fast_mode: bool = False,
):
    """
    创建 LangGraph 工作流 - 简化架构（Analyzer和Router合并）

    Args:
        analyzer: 分析 Agent（已包含路由功能）
        tabular_agent: 表格格式专用 Agent
        kv_agent: 键值对格式专用 Agent
        description_agent: 描述性格式专用 Agent
        validator: 验证 Agent
        memory: 记忆系统
        fast_mode: 快速模式（跳过验证）

    Returns:
        StateGraph 实例
    """
    workflow = StateGraph(AgentState)

    # 添加节点
    workflow.add_node("analyze", analyze_node(analyzer))
    workflow.add_node("split_blocks", split_blocks_node(analyzer))
    workflow.add_node("group_blocks", group_blocks_node())
    workflow.add_node("generate", generate_node(tabular_agent, kv_agent, description_agent))
    workflow.add_node("merge", merge_node())
    workflow.add_node("validate", validate_node(validator))
    workflow.add_node("finalize", finalize_node)

    # 定义工作流
    workflow.set_entry_point("analyze")

    # 状态转换：analyze -> split_blocks -> group_blocks -> generate -> merge -> validate
    workflow.add_edge("analyze", "split_blocks")
    workflow.add_edge("split_blocks", "group_blocks")
    workflow.add_edge("group_blocks", "generate")
    workflow.add_edge("generate", "merge")
    
    if fast_mode:
        # 快速模式：跳过验证，直接完成
        workflow.add_edge("merge", "finalize")
        logger.info("⚡ [工作流] 快速模式：跳过验证阶段")
    else:
        # 标准模式：merge -> validate -> (regenerate/finalize)
        workflow.add_edge("merge", "validate")
        
        # 条件路由：验证通过则完成，否则重新生成
        workflow.add_conditional_edges(
            "validate",
            should_regenerate,
            {
                "regenerate": "generate",  # 重新生成（会重新合并）
                "finalize": "finalize",
            }
        )

    workflow.add_edge("finalize", END)

    return workflow.compile()


def analyze_node(analyzer: AnalyzerAgent):
    """分析节点 - 执行分析并路由决策（合并Router功能）"""
    def node(state: AgentState) -> AgentState:
        logger.info("🔍 [分析 Agent] 开始分析日志文件并确定路由...")
        file_path = state["file_path"]
        
        try:
            # AnalyzerAgent现在返回包含routing信息的结果
            analysis_result = analyzer.analyze(file_path)
            
            state["analysis_result"] = analysis_result
            
            # 从routing信息中提取路由结果
            routing = analysis_result.get("routing", {})
            format_type = routing.get("format_type", "unknown")
            agent_type = routing.get("agent_type", "tabular_agent")
            
            state["messages"].append(HumanMessage(
                content=f"分析完成。文件类型: {analysis_result['pattern_info']['pattern_type']}, "
                       f"路由决策: {format_type} -> {agent_type}"
            ))
            state["next_step"] = "split_blocks"
            
            logger.info(f"✓ [分析 Agent] 分析完成: {analysis_result['pattern_info']['pattern_type']}")
            logger.info(f"✓ [分析 Agent] 路由决策: {format_type} -> {agent_type} "
                       f"(置信度: {routing.get('confidence', 0.0):.2f})")
        except Exception as e:
            logger.error(f"✗ [分析 Agent] 分析失败: {e}", exc_info=True)
            raise
        
        return state
    
    return node


def split_blocks_node(analyzer: AnalyzerAgent):
    """块拆分节点 - 将文件拆分为格式块"""
    def node(state: AgentState) -> AgentState:
        logger.info("🔪 [块拆分] 开始拆分文件为格式块...")
        file_path = state["file_path"]
        
        try:
            # 调用AnalyzerAgent的split_into_blocks方法
            blocks_result = analyzer.split_into_blocks(file_path)
            blocks = blocks_result.get("blocks", [])
            
            state["blocks"] = blocks
            state["messages"].append(HumanMessage(
                content=f"文件拆分为 {len(blocks)} 个块"
            ))
            state["next_step"] = "group_blocks"
            
            logger.info(f"✓ [块拆分] 文件拆分为 {len(blocks)} 个块")
        except Exception as e:
            logger.error(f"✗ [块拆分] 拆分失败: {e}", exc_info=True)
            raise
        
        return state
    
    return node


def group_blocks_node():
    """块分组节点 - 按blockType分组块"""
    def node(state: AgentState) -> AgentState:
        logger.info("📦 [块分组] 开始按类型分组块...")
        
        blocks = state.get("blocks", [])
        grouped_blocks = {}
        
        for block in blocks:
            block_type = block.get("blockType", "DescriptiveText")
            if block_type not in grouped_blocks:
                grouped_blocks[block_type] = []
            grouped_blocks[block_type].append(block)
        
        state["grouped_blocks"] = grouped_blocks
        state["messages"].append(HumanMessage(
            content=f"块分组完成: {', '.join(f'{k}({len(v)})' for k, v in grouped_blocks.items())}"
        ))
        state["next_step"] = "generate"
        
        logger.info(f"✓ [块分组] 块分组完成: {', '.join(f'{k}({len(v)})' for k, v in grouped_blocks.items())}")
        
        return state
    
    return node


def generate_node(tabular_agent: TabularAgent, kv_agent: KVAgent, description_agent: DescriptionAgent):
    """代码生成节点 - 为每个blockType生成对应的脚本"""
    def node(state: AgentState) -> AgentState:
        import time
        from datetime import datetime
        
        grouped_blocks = state.get("grouped_blocks", {})
        analysis_result = state.get("analysis_result", {})
        file_path = state.get("file_path", "")
        
        # 获取项目根目录和tmp目录
        from .core.utils.path_utils import get_project_root
        project_root = get_project_root()
        tmp_dir = project_root / "converters" / "tmp"
        tmp_dir.mkdir(parents=True, exist_ok=True)
        
        generated_scripts = {}
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 为每个blockType生成脚本
        for block_type, blocks in grouped_blocks.items():
            if not blocks:
                continue
            
            # 选择对应的Agent
            if block_type == "Table":
                agent = tabular_agent
                agent_name = "表格 Agent"
                emoji = "📊"
            elif block_type == "KeyValues":
                agent = kv_agent
                agent_name = "KV Agent"
                emoji = "🔑"
            elif block_type == "DescriptiveText":
                agent = description_agent
                agent_name = "描述 Agent"
                emoji = "📝"
            else:
                logger.warning(f"⚠️ [生成] 未知块类型: {block_type}，跳过")
                continue
            
            logger.info(f"{emoji} [{agent_name}] 开始为 {len(blocks)} 个 {block_type} 块生成脚本...")
            
            try:
                # 调用Agent生成脚本（传入块列表）
                generated_code = agent.generate(
                    analysis_result,
                    blocks=blocks,
                    block_type=block_type
                )
                
                # 保存脚本到tmp目录
                script_filename = f"{block_type.lower()}_{timestamp}.py"
                script_path = tmp_dir / script_filename
                
                with open(script_path, "w", encoding="utf-8") as f:
                    f.write(generated_code)
                
                generated_scripts[block_type] = str(script_path)
                logger.info(f"✓ [{agent_name}] 脚本已保存到: {script_path}")
                
            except Exception as e:
                logger.error(f"✗ [{agent_name}] 生成脚本失败: {e}", exc_info=True)
                raise
        
        state["generated_scripts"] = generated_scripts
        state["messages"].append(HumanMessage(
            content=f"已生成 {len(generated_scripts)} 个脚本"
        ))
        state["next_step"] = "merge"
        
        logger.info(f"✓ [生成] 所有脚本生成完成，共 {len(generated_scripts)} 个")
        
        return state

    return node


def merge_node():
    """脚本合并节点 - 合并所有生成的脚本"""
    def node(state: AgentState) -> AgentState:
        from .core.tools.script_merger import merge_scripts
        
        logger.info("🔗 [脚本合并] 开始合并脚本...")
        
        generated_scripts = state.get("generated_scripts", {})
        blocks = state.get("blocks", [])
        
        if not generated_scripts:
            logger.warning("⚠️ [脚本合并] 没有生成的脚本，跳过合并")
            state["merged_code"] = ""
            state["generated_code"] = ""
            state["next_step"] = "validate"
            return state
        
        try:
            # 合并脚本
            merged_code = merge_scripts(generated_scripts, blocks)
            
            state["merged_code"] = merged_code
            state["generated_code"] = merged_code  # 兼容旧版本
            state["messages"].append(HumanMessage(
                content=f"脚本合并完成，共合并 {len(generated_scripts)} 个脚本"
            ))
            state["next_step"] = "validate"
            
            logger.info(f"✓ [脚本合并] 脚本合并完成")
        except Exception as e:
            logger.error(f"✗ [脚本合并] 合并失败: {e}", exc_info=True)
            raise
        
        return state
    
    return node


def validate_node(validator: ValidatorAgent):
    """验证节点 - 使用确定性验证"""
    def node(state: AgentState) -> AgentState:
        logger.info("✅ [验证 Agent] 开始验证生成的代码...")
        
        generated_code = state["generated_code"]
        file_path = state["file_path"]
        
        try:
            # 使用确定性验证，传入文件路径用于测试
            validation_result = validator.validate(generated_code, file_path)
            
            state["validation_result"] = validation_result
            
            # 提取错误信息
            errors = validation_result.get("errors", [])
            stderr = validation_result.get("stderr", "")
            
            if stderr:
                errors.append(f"执行错误: {stderr[:500]}")  # 限制长度
            
            state["validation_errors"] = errors
            state["previous_code"] = generated_code
            
            # 保存部分成功的结果
            if validation_result.get("partial_success", False):
                state["partial_results"] = {
                    "successful_blocks": validation_result.get("successful_blocks", []),
                    "stdout": validation_result.get("stdout", "")
                }
            
            state["messages"].append(HumanMessage(
                content=f"验证完成。有效: {validation_result.get('overall_valid', False)}, 错误数: {len(errors)}"
            ))
            
            if validation_result.get("overall_valid", False):
                logger.info("✓ [验证 Agent] 代码验证通过")
                state["next_step"] = "finalize"
            else:
                error_summary = "; ".join(errors[:3])  # 只显示前3个错误
                logger.warning(f"⚠ [验证 Agent] 代码验证未通过: {error_summary}")
                if len(errors) > 3:
                    logger.debug(f"完整错误列表: {errors}")
                state["next_step"] = "generate"
        except Exception as e:
            logger.error(f"✗ [验证 Agent] 验证过程出错: {e}", exc_info=True)
            raise
        
        return state
    
    return node


def finalize_node(state: AgentState) -> AgentState:
    """最终化节点：保存合并后的代码"""
    logger.info("📝 [最终化] 保存合并后的代码...")
    
    output_path = state["output_path"]
    # 优先使用merged_code，如果没有则使用generated_code（兼容旧版本）
    merged_code = state.get("merged_code", "")
    generated_code = state.get("generated_code", "")
    code_to_save = merged_code if merged_code else generated_code
    
    if not code_to_save:
        logger.warning("⚠️ [最终化] 没有代码可保存")
        state["messages"].append(HumanMessage(content="没有代码可保存"))
        state["next_step"] = "finalize"
        return state
    
    try:
        # 确保输出目录存在
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
            logger.debug(f"创建输出目录: {output_dir}")
        
        # 保存代码
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(code_to_save)
        
        logger.info(f"✓ [最终化] 代码已保存到: {output_path}")
        state["messages"].append(HumanMessage(content=f"代码已保存到 {output_path}"))
    except Exception as e:
        logger.error(f"✗ [最终化] 保存代码失败: {e}", exc_info=True)
        state["messages"].append(HumanMessage(content=f"保存失败: {e}"))
        raise
    
    state["next_step"] = "finalize"
    return state


def should_regenerate(state: AgentState) -> Literal["regenerate", "finalize"]:
    """
    判断是否需要重新生成代码
    
    Args:
        state: 当前状态
        
    Returns:
        "regenerate" 或 "finalize"
    """
    validation_result = state.get("validation_result", {})
    
    # 如果验证通过，则完成
    if validation_result.get("overall_valid", False):
        return "finalize"
    
    # 检查是否有部分成功
    partial_success = validation_result.get("partial_success", False)
    regenerate_count = state.get("regenerate_count", 0)
    
    # 如果有部分成功，允许更多次重试
    max_retries = 5 if partial_success else 3
    
    # 如果有错误，重新生成（但限制次数避免无限循环）
    errors = validation_result.get("errors", [])
    if errors:
        if regenerate_count < max_retries:
            state["regenerate_count"] = regenerate_count + 1
            logger.info(f"🔄 [工作流] 第 {regenerate_count + 1} 次重新生成（最多 {max_retries} 次）")
            return "regenerate"
        else:
            logger.warning(f"⚠️ [工作流] 已达到最大重试次数 ({max_retries})，停止重新生成")
            # 如果有部分成功，仍然保存结果
            if partial_success:
                logger.info("ℹ️ [工作流] 检测到部分成功，将保存部分结果")
    
    # 默认完成（即使有小问题）
    return "finalize"

