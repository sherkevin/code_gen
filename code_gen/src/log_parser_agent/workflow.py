"""
LangGraph 工作流定义 - 路由Agent架构
"""
import os
from typing import TypedDict, Annotated, Literal, Optional
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage, HumanMessage

from .core.agents import AnalyzerAgent, RouterAgent, TabularAgent, KVAgent, DescriptionAgent, ValidatorAgent
from .core.memory import ConversationMemory
from .core.utils.logger import get_logger

logger = get_logger(__name__)


class AgentState(TypedDict):
    """Agent 状态定义 - 路由架构"""
    file_path: str
    output_path: str
    routing_result: dict  # 路由结果：format_type, agent_type, confidence
    analysis_result: dict  # 分析结果
    generated_code: str
    validation_result: dict
    validation_errors: list  # 验证错误列表
    previous_code: str  # 上一次生成的代码（用于修正）
    partial_results: dict  # 部分成功的结果
    messages: Annotated[list[BaseMessage], add_messages]
    next_step: Literal["route", "analyze", "generate", "validate", "finalize"]
    regenerate_count: int


def create_workflow(
    analyzer: AnalyzerAgent,
    router: RouterAgent,
    tabular_agent: TabularAgent,
    kv_agent: KVAgent,
    description_agent: DescriptionAgent,
    validator: ValidatorAgent,
    memory: Optional[ConversationMemory] = None,
    fast_mode: bool = False,
):
    """
    创建 LangGraph 工作流 - 路由Agent架构

    Args:
        analyzer: 分析 Agent
        router: 路由 Agent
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
    workflow.add_node("route", route_node(router))
    workflow.add_node("analyze", analyze_node(analyzer))
    workflow.add_node("generate", generate_node(tabular_agent, kv_agent, description_agent))
    workflow.add_node("validate", validate_node(validator))
    workflow.add_node("finalize", finalize_node)

    # 定义工作流
    workflow.set_entry_point("analyze")

    # 状态转换：analyze -> route -> generate
    workflow.add_edge("analyze", "route")
    workflow.add_edge("route", "generate")
    
    if fast_mode:
        # 快速模式：跳过验证，直接完成
        workflow.add_edge("generate", "finalize")
        logger.info("⚡ [工作流] 快速模式：跳过验证阶段")
    else:
        # 标准模式：generate -> validate -> (regenerate/finalize)
        workflow.add_edge("generate", "validate")
        
        # 条件路由：验证通过则完成，否则重新生成
        workflow.add_conditional_edges(
            "validate",
            should_regenerate,
            {
                "regenerate": "generate",
                "finalize": "finalize",
            }
        )

    workflow.add_edge("finalize", END)

    return workflow.compile()


def route_node(router: RouterAgent):
    """路由节点 - 基于分析结果进行路由"""
    def node(state: AgentState) -> AgentState:
        file_path = state["file_path"]
        analysis_result = state.get("analysis_result")

        # 基于分析结果进行路由
        routing_result = router.route(file_path, analysis_result)

        state["routing_result"] = routing_result
        state["messages"].append(HumanMessage(
            content=f"路由完成。格式类型: {routing_result['format_type']}, 推荐Agent: {routing_result['agent_type']}"
        ))
        state["next_step"] = "generate"

        logger.info(f"✓ [路由 Agent] 路由完成: {routing_result['format_type']} -> {routing_result['agent_type']}")
        return state

    return node


def analyze_node(analyzer: AnalyzerAgent):
    """分析节点 - 首先执行分析"""
    def node(state: AgentState) -> AgentState:
        logger.info("🔍 [分析 Agent] 开始分析日志文件...")
        file_path = state["file_path"]
        
        try:
            analysis_result = analyzer.analyze(file_path)
            
            state["analysis_result"] = analysis_result
            state["messages"].append(HumanMessage(
                content=f"分析完成。文件类型: {analysis_result['pattern_info']['pattern_type']}"
            ))
            state["next_step"] = "route"
            
            logger.info(f"✓ [分析 Agent] 分析完成: {analysis_result['pattern_info']['pattern_type']}")
        except Exception as e:
            logger.error(f"✗ [分析 Agent] 分析失败: {e}", exc_info=True)
            raise
        
        return state
    
    return node


def generate_node(tabular_agent: TabularAgent, kv_agent: KVAgent, description_agent: DescriptionAgent):
    """代码生成节点 - 根据路由结果选择专用Agent，支持修正模式"""
    def node(state: AgentState) -> AgentState:
        routing_result = state["routing_result"]
        agent_type = routing_result["agent_type"]

        # 根据路由结果选择对应的专用Agent
        if agent_type == "tabular_agent":
            agent = tabular_agent
            agent_name = "表格 Agent"
            emoji = "📊"
        elif agent_type == "kv_agent":
            agent = kv_agent
            agent_name = "KV Agent"
            emoji = "🔑"
        elif agent_type == "description_agent":
            agent = description_agent
            agent_name = "描述 Agent"
            emoji = "📝"
        else:
            # 降级到通用Agent（如果有的话）
            logger.warning(f"⚠️ [路由] 未知Agent类型: {agent_type}，使用通用处理")
            agent = tabular_agent  # 默认使用表格Agent
            agent_name = "通用 Agent"
            emoji = "🤖"

        # 检查是否为修正模式
        validation_errors = state.get("validation_errors", [])
        previous_code = state.get("previous_code", "")
        is_correction_mode = validation_errors and previous_code

        if is_correction_mode:
            logger.info(f"{emoji} [{agent_name}] 开始修正代码（基于验证错误）...")
        else:
            logger.info(f"{emoji} [{agent_name}] 开始生成 Python 代码...")

        analysis_result = state["analysis_result"]
        
        try:
            # 传递修正参数
            if is_correction_mode:
                generated_code = agent.generate(
                    analysis_result,
                    validation_errors=validation_errors,
                    previous_code=previous_code
                )
            else:
                generated_code = agent.generate(analysis_result)

            state["generated_code"] = generated_code
            state["messages"].append(HumanMessage(content=f"{agent_name}代码生成完成"))
            state["next_step"] = "validate"

            logger.info(f"✓ [{agent_name}] 代码生成完成")
        except Exception as e:
            logger.error(f"✗ [{agent_name}] 代码生成失败: {e}", exc_info=True)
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
    """最终化节点：保存生成的代码"""
    logger.info("📝 [最终化] 保存生成的代码...")
    
    output_path = state["output_path"]
    generated_code = state["generated_code"]
    
    try:
        # 确保输出目录存在
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
            logger.debug(f"创建输出目录: {output_dir}")
        
        # 保存代码
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(generated_code)
        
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

