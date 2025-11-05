"""
LangGraph 工作流定义
"""
import os
from typing import TypedDict, Annotated, Literal
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage, HumanMessage

from .core.agents import AnalyzerAgent, GeneratorAgent, ValidatorAgent


class AgentState(TypedDict):
    """Agent 状态定义"""
    file_path: str
    output_path: str
    analysis_result: dict
    generated_code: str
    validation_result: dict
    messages: Annotated[list[BaseMessage], add_messages]
    next_step: Literal["analyze", "generate", "validate", "finalize"]
    regenerate_count: int


def create_workflow(
    analyzer: AnalyzerAgent,
    generator: GeneratorAgent,
    validator: ValidatorAgent,
) -> StateGraph:
    """
    创建 LangGraph 工作流
    
    Args:
        analyzer: 分析 Agent
        generator: 代码生成 Agent
        validator: 验证 Agent
        
    Returns:
        StateGraph 实例
    """
    workflow = StateGraph(AgentState)
    
    # 添加节点
    workflow.add_node("analyze", analyze_node(analyzer))
    workflow.add_node("generate", generate_node(generator))
    workflow.add_node("validate", validate_node(validator))
    workflow.add_node("finalize", finalize_node)
    
    # 定义工作流
    workflow.set_entry_point("analyze")
    
    # 状态转换
    workflow.add_edge("analyze", "generate")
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


def analyze_node(analyzer: AnalyzerAgent):
    """分析节点"""
    def node(state: AgentState) -> AgentState:
        print("🔍 [分析 Agent] 开始分析日志文件...")
        file_path = state["file_path"]
        
        analysis_result = analyzer.analyze(file_path)
        
        state["analysis_result"] = analysis_result
        state["messages"].append(HumanMessage(
            content=f"分析完成。文件类型: {analysis_result['pattern_info']['pattern_type']}"
        ))
        state["next_step"] = "generate"
        
        print(f"✓ [分析 Agent] 分析完成: {analysis_result['pattern_info']['pattern_type']}")
        return state
    
    return node


def generate_node(generator: GeneratorAgent):
    """代码生成节点"""
    def node(state: AgentState) -> AgentState:
        print("💻 [代码生成 Agent] 开始生成 Python 代码...")
        
        analysis_result = state["analysis_result"]
        generated_code = generator.generate(analysis_result)
        
        state["generated_code"] = generated_code
        state["messages"].append(HumanMessage(content="代码生成完成"))
        state["next_step"] = "validate"
        
        print("✓ [代码生成 Agent] 代码生成完成")
        return state
    
    return node


def validate_node(validator: ValidatorAgent):
    """验证节点"""
    def node(state: AgentState) -> AgentState:
        print("✅ [验证 Agent] 开始验证生成的代码...")
        
        generated_code = state["generated_code"]
        validation_result = validator.validate(generated_code)
        
        state["validation_result"] = validation_result
        state["messages"].append(HumanMessage(
            content=f"验证完成。有效: {validation_result.get('overall_valid', False)}"
        ))
        
        if validation_result.get("overall_valid", False):
            print("✓ [验证 Agent] 代码验证通过")
            state["next_step"] = "finalize"
        else:
            print("⚠ [验证 Agent] 代码验证未通过，需要重新生成")
            state["next_step"] = "generate"
        
        return state
    
    return node


def finalize_node(state: AgentState) -> AgentState:
    """最终化节点：保存生成的代码"""
    print("📝 [最终化] 保存生成的代码...")
    
    output_path = state["output_path"]
    generated_code = state["generated_code"]
    
    try:
        # 确保输出目录存在
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
        
        # 保存代码
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(generated_code)
        
        print(f"✓ [最终化] 代码已保存到: {output_path}")
        state["messages"].append(HumanMessage(content=f"代码已保存到 {output_path}"))
    except Exception as e:
        print(f"✗ [最终化] 保存代码失败: {e}")
        state["messages"].append(HumanMessage(content=f"保存失败: {e}"))
    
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
    
    # 如果有严重错误，重新生成（但限制次数避免无限循环）
    errors = validation_result.get("errors", [])
    if errors:
        regenerate_count = state.get("regenerate_count", 0)
        if regenerate_count < 2:  # 最多重新生成2次
            state["regenerate_count"] = regenerate_count + 1
            return "regenerate"
    
    # 默认完成（即使有小问题）
    return "finalize"

