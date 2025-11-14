"""
GAN架构的迭代优化Workflow

工作流程：
1. Generator生成初始代码
2. Critic评估代码质量并给出评分和反馈
3. 如果评分未达到阈值，Generator根据反馈优化代码
4. 重复步骤2-3，直到评分达到阈值或达到最大迭代次数
"""
import os
from typing import TypedDict, Annotated, Literal, Optional, Dict, Any
from pathlib import Path
from langgraph.graph import StateGraph, END
from langchain_core.messages import BaseMessage

from ..agents import (
    AnalyzerAgent, RouterAgent, TabularAgent, KVAgent, DescriptionAgent
)
# 直接从模块导入CriticAgent（运行时已验证可用）
from ..agents.critic_agent import CriticAgent  # type: ignore[import-untyped]
from ..memory import ConversationMemory
from ..utils.logger import get_logger
from ..utils.path_utils import find_next_version_path

logger = get_logger(__name__)


class GANState(TypedDict):
    """GAN Workflow状态定义"""
    file_path: str                    # 输入文件路径
    output_path: str                  # 输出脚本路径
    routing_result: dict              # 路由结果
    analysis_result: dict             # 分析结果
    generated_code: str               # 当前生成的代码
    critic_score: float              # Critic评分
    critic_feedback: str              # Critic反馈（Markdown格式）
    feedback_file_path: str           # 反馈文件路径
    iteration: int                   # 当前迭代次数
    max_iterations: int              # 最大迭代次数
    threshold: float                 # 质量阈值
    meets_threshold: bool            # 是否达到阈值
    previous_code: str               # 上一次生成的代码
    previous_score: float            # 上一次的评分
    messages: Annotated[list[BaseMessage], lambda x, y: x + y]
    next_step: Literal["analyze", "route", "generate", "critic", "optimize", "finalize"]


def create_gan_workflow(
    analyzer: AnalyzerAgent,
    router: RouterAgent,
    tabular_agent: TabularAgent,
    kv_agent: KVAgent,
    description_agent: DescriptionAgent,
    critic: CriticAgent,
    memory: Optional[ConversationMemory] = None,
    max_iterations: int = 5,
    threshold: float = 80.0,
):
    """
    创建GAN架构的迭代优化Workflow
    
    Args:
        analyzer: 分析Agent
        router: 路由Agent
        tabular_agent: 表格格式专用Agent
        kv_agent: 键值对格式专用Agent
        description_agent: 描述性格式专用Agent
        critic: Critic Agent（评估代码质量）
        memory: 记忆系统
        max_iterations: 最大迭代次数（默认5次）
        threshold: 质量阈值（默认80分）
    
    Returns:
        StateGraph实例
    """
    workflow = StateGraph(GANState)
    
    # 添加节点
    workflow.add_node("analyze", analyze_node(analyzer))
    workflow.add_node("route", route_node(router))
    workflow.add_node("generate", generate_node(tabular_agent, kv_agent, description_agent))
    workflow.add_node("critic", critic_node(critic))
    workflow.add_node("optimize", optimize_node(tabular_agent, kv_agent, description_agent))
    workflow.add_node("finalize", finalize_node)
    
    # 定义工作流
    workflow.set_entry_point("analyze")
    
    # 初始流程：analyze -> route -> generate -> critic
    workflow.add_edge("analyze", "route")
    workflow.add_edge("route", "generate")
    workflow.add_edge("generate", "critic")
    
    # 条件路由：根据critic评分决定下一步
    workflow.add_conditional_edges(
        "critic",
        should_continue_optimization,
        {
            "optimize": "optimize",      # 未达到阈值，继续优化
            "finalize": "finalize",      # 达到阈值或达到最大迭代次数，完成
        }
    )
    
    # 优化后再次评估
    workflow.add_edge("optimize", "critic")
    
    # 完成
    workflow.add_edge("finalize", END)
    
    return workflow.compile()


def analyze_node(analyzer: AnalyzerAgent):
    """分析节点"""
    def node(state: GANState) -> GANState:
        logger.info("🔍 [GAN Workflow] 分析阶段...")
        file_path = state["file_path"]
        analysis_result = analyzer.analyze(file_path)
        state["analysis_result"] = analysis_result
        state["next_step"] = "route"
        return state
    return node


def route_node(router: RouterAgent):
    """路由节点"""
    def node(state: GANState) -> GANState:
        logger.info("🔀 [GAN Workflow] 路由阶段...")
        file_path = state["file_path"]
        analysis_result = state["analysis_result"]
        routing_result = router.route(file_path, analysis_result)
        state["routing_result"] = routing_result
        state["next_step"] = "generate"
        return state
    return node


def generate_node(tabular_agent: TabularAgent, kv_agent: KVAgent, description_agent: DescriptionAgent):
    """生成节点"""
    def node(state: GANState) -> GANState:
        logger.info("📝 [GAN Workflow] 生成阶段...")
        
        routing_result = state["routing_result"]
        agent_type = routing_result.get("agent_type", "kv_agent")
        analysis_result = state["analysis_result"]
        
        # 选择对应的Agent
        if agent_type == "tabular_agent":
            agent = tabular_agent
        elif agent_type == "kv_agent":
            agent = kv_agent
        elif agent_type == "description_agent":
            agent = description_agent
        else:
            agent = kv_agent  # 默认使用KV Agent
        
        # 生成代码
        generated_code = agent.generate(analysis_result)
        state["generated_code"] = generated_code
        state["previous_code"] = generated_code
        state["next_step"] = "critic"
        
        return state
    return node


def critic_node(critic: CriticAgent):
    """Critic评估节点"""
    def node(state: GANState) -> GANState:
        iteration = state.get("iteration", 0) + 1
        state["iteration"] = iteration
        
        logger.info(f"🎯 [GAN Workflow] Critic评估阶段 (迭代 {iteration}/{state.get('max_iterations', 5)})...")
        
        generated_code = state["generated_code"]
        file_path = state["file_path"]
        previous_score = state.get("previous_score")
        threshold = state.get("threshold", 80.0)
        
        # Critic评估
        evaluation = critic.evaluate(
            code=generated_code,
            test_file_path=file_path,
            previous_score=previous_score
        )
        
        # 更新状态
        state["critic_score"] = evaluation["score"]
        state["critic_feedback"] = evaluation["feedback_markdown"]
        state["meets_threshold"] = evaluation["meets_threshold"]
        state["previous_score"] = evaluation["score"]
        
        # 保存反馈文件
        feedback_file = _save_feedback_file(state)
        state["feedback_file_path"] = feedback_file
        
        logger.info(f"📊 [GAN Workflow] Critic评分: {evaluation['score']:.1f}/{threshold}")
        logger.info(f"{'✓' if evaluation['meets_threshold'] else '✗'} [GAN Workflow] 是否达到阈值: {evaluation['meets_threshold']}")
        
        state["next_step"] = "critic"
        return state
    return node


def optimize_node(tabular_agent: TabularAgent, kv_agent: KVAgent, description_agent: DescriptionAgent):
    """优化节点：根据Critic反馈优化代码"""
    def node(state: GANState) -> GANState:
        logger.info("🔧 [GAN Workflow] 优化阶段...")
        
        routing_result = state["routing_result"]
        agent_type = routing_result.get("agent_type", "kv_agent")
        feedback_file = state["feedback_file_path"]
        current_code = state["generated_code"]
        
        # 选择对应的Agent
        if agent_type == "tabular_agent":
            agent = tabular_agent
        elif agent_type == "kv_agent":
            agent = kv_agent
        elif agent_type == "description_agent":
            agent = description_agent
        else:
            agent = kv_agent
        
        # 读取反馈内容（转换为绝对路径）
        try:
            from ..utils.path_utils import get_project_root
            project_root = get_project_root()
            feedback_path = project_root / feedback_file if not Path(feedback_file).is_absolute() else Path(feedback_file)
            
            with open(feedback_path, "r", encoding="utf-8") as f:
                feedback_content = f.read()
        except Exception as e:
            logger.error(f"无法读取反馈文件: {e}")
            state["next_step"] = "finalize"
            return state
        
        # 使用Agent优化代码
        from ..tools.critic_parser import parse_critic_feedback
        from ..tools.code_parser import parse_code_sections, extract_section_code, replace_section_code
        
        feedback_dict = parse_critic_feedback(feedback_content)
        sections = parse_code_sections(current_code)
        
        optimized_code = current_code
        
        # 根据反馈优化对应的代码块
        if feedback_dict.get("table") and "table" in sections:
            section_code = extract_section_code(optimized_code, "table")
            if section_code and hasattr(agent, "optimize_section"):
                optimized_section = agent.optimize_section(
                    section_code,
                    feedback_dict["table"],
                    optimized_code
                )
                optimized_code = replace_section_code(optimized_code, "table", optimized_section)
        
        if feedback_dict.get("kv") and "kv" in sections:
            section_code = extract_section_code(optimized_code, "kv")
            if section_code and hasattr(agent, "optimize_section"):
                optimized_section = agent.optimize_section(
                    section_code,
                    feedback_dict["kv"],
                    optimized_code
                )
                optimized_code = replace_section_code(optimized_code, "kv", optimized_section)
        
        if feedback_dict.get("description") and "description" in sections:
            section_code = extract_section_code(optimized_code, "description")
            if section_code and hasattr(agent, "optimize_section"):
                optimized_section = agent.optimize_section(
                    section_code,
                    feedback_dict["description"],
                    optimized_code
                )
                optimized_code = replace_section_code(optimized_code, "description", optimized_section)
        
        # 如果有整体评价，也进行优化
        if feedback_dict.get("overall"):
            overall_feedback = feedback_dict["overall"]
            # 对所有相关代码块进行优化
            for section_type in ["table", "kv", "description"]:
                if section_type in sections:
                    section_code = extract_section_code(optimized_code, section_type)
                    if section_code and hasattr(agent, "optimize_section"):
                        optimized_section = agent.optimize_section(
                            section_code,
                            f"整体评价: {overall_feedback}",
                            optimized_code
                        )
                        optimized_code = replace_section_code(optimized_code, section_type, optimized_section)
        
        state["generated_code"] = optimized_code
        state["previous_code"] = current_code
        state["next_step"] = "critic"
        
        return state
    return node


def finalize_node(state: GANState) -> GANState:
    """最终化节点：保存代码"""
    logger.info("💾 [GAN Workflow] 最终化阶段...")
    
    output_path = state["output_path"]
    generated_code = state["generated_code"]
    
    # 确保输出目录存在
    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 保存代码
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(generated_code)
    
    logger.info(f"✓ [GAN Workflow] 代码已保存到: {output_path}")
    logger.info(f"📊 [GAN Workflow] 最终评分: {state.get('critic_score', 0):.1f}")
    logger.info(f"🔄 [GAN Workflow] 总迭代次数: {state.get('iteration', 0)}")
    
    state["next_step"] = "finalize"
    return state


def should_continue_optimization(state: GANState) -> Literal["optimize", "finalize"]:
    """判断是否继续优化"""
    iteration = state.get("iteration", 0)
    max_iterations = state.get("max_iterations", 5)
    meets_threshold = state.get("meets_threshold", False)
    
    if meets_threshold:
        logger.info("✓ [GAN Workflow] 达到质量阈值，完成优化")
        return "finalize"
    
    if iteration >= max_iterations:
        logger.warning(f"⚠️ [GAN Workflow] 达到最大迭代次数 ({max_iterations})，停止优化")
        return "finalize"
    
    logger.info(f"🔄 [GAN Workflow] 继续优化 (迭代 {iteration}/{max_iterations})")
    return "optimize"


def _save_feedback_file(state: GANState) -> str:
    """保存反馈文件"""
    output_path = Path(state["output_path"])
    output_dir = output_path.parent
    iteration = state.get("iteration", 0)
    
    feedback_file = output_dir / f"critic_feedback_iter_{iteration}.md"
    
    with open(feedback_file, "w", encoding="utf-8") as f:
        f.write(state["critic_feedback"])
    
    # 返回相对于项目根目录的路径
    from ..utils.path_utils import get_project_root
    project_root = get_project_root()
    try:
        return str(feedback_file.relative_to(project_root))
    except ValueError:
        return str(feedback_file)

