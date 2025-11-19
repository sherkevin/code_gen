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
    tmp_dir: str  # 临时代码目录路径（每次运行创建的唯一文件夹，用于保存生成的代码）
    log_dir: str  # 日志目录路径（每次运行创建的唯一文件夹，用于保存agent输入输出JSON）
    analysis_result: dict  # 分析结果（包含routing信息）
    blocks: list  # 块列表
    blocks_json_path: str  # blocks JSON文件路径（保存在log目录）
    split_block_script_path: str  # split_block函数脚本路径（保存在tmp目录）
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
        import json
        from pathlib import Path
        
        logger.info("🔍 [分析 Agent] 开始分析日志文件并确定路由...")
        file_path = state["file_path"]
        log_dir = Path(state.get("log_dir", ""))
        
        try:
            # 保存输入到log目录
            input_data = {
                "file_path": file_path,
                "node": "analyze"
            }
            input_file = log_dir / "analyze_input.json"
            with open(input_file, "w", encoding="utf-8") as f:
                json.dump(input_data, f, ensure_ascii=False, indent=2)
            
            # AnalyzerAgent现在返回包含routing信息的结果
            analysis_result = analyzer.analyze(file_path)
            
            state["analysis_result"] = analysis_result
            
            # 保存输出到log目录
            output_file = log_dir / "analyze_output.json"
            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(analysis_result, f, ensure_ascii=False, indent=2)
            
            logger.info(f"✓ [分析 Agent] 输入已保存到: {input_file}")
            logger.info(f"✓ [分析 Agent] 输出已保存到: {output_file}")
            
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
        import json
        from datetime import datetime
        from pathlib import Path
        
        logger.info("🔪 [块拆分] 开始拆分文件为格式块...")
        file_path = state["file_path"]
        log_dir = Path(state.get("log_dir", ""))
        tmp_dir = Path(state.get("tmp_dir", ""))
        
        try:
            # 保存输入到log目录
            input_data = {
                "file_path": file_path,
                "node": "split_blocks"
            }
            input_file = log_dir / "split_blocks_input.json"
            with open(input_file, "w", encoding="utf-8") as f:
                json.dump(input_data, f, ensure_ascii=False, indent=2)
            
            # 调用AnalyzerAgent的split_into_blocks方法
            blocks_result = analyzer.split_into_blocks(file_path)
            blocks = blocks_result.get("blocks", [])
            split_block_code = blocks_result.get("split_block_code", "")
            
            # 验证split_block_code不为空（这是必须的）
            if not split_block_code or not split_block_code.strip():
                error_msg = "split_block函数代码为空！这是严重错误，无法继续处理。"
                logger.error(f"❌ [块拆分] {error_msg}")
                raise ValueError(error_msg)
            
            # 保存split_block函数到tmp目录
            split_block_script_path = tmp_dir / "split_block_script.py"
            with open(split_block_script_path, "w", encoding="utf-8") as f:
                f.write(split_block_code)
            logger.info(f"✓ [块拆分] split_block函数已保存到: {split_block_script_path} (代码长度: {len(split_block_code)} 字符)")
            state["split_block_script_path"] = str(split_block_script_path)
            
            # 保存blocks的JSON到log目录
            blocks_json_path = log_dir / "blocks.json"
            with open(blocks_json_path, "w", encoding="utf-8") as f:
                json.dump(blocks_result, f, ensure_ascii=False, indent=2)
            
            # 保存输出到log目录
            output_file = log_dir / "split_blocks_output.json"
            output_data = {
                "total_blocks": len(blocks),
                "blocks_summary": [
                    {
                        "id": b.get("id"),
                        "blockType": b.get("blockType"),
                        "start_line": b.get("start_line"),
                        "end_line": b.get("end_line")
                    }
                    for b in blocks
                ],
                "blocks_json_path": str(blocks_json_path)
            }
            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(output_data, f, ensure_ascii=False, indent=2)
            
            logger.info(f"✓ [块拆分] 输入已保存到: {input_file}")
            logger.info(f"✓ [块拆分] 输出已保存到: {output_file}")
            logger.info(f"✓ [块拆分] blocks JSON已保存到: {blocks_json_path}")
            
            state["blocks"] = blocks
            state["blocks_json_path"] = str(blocks_json_path)  # 保存JSON路径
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
        import json
        from pathlib import Path
        
        logger.info("📦 [块分组] 开始按类型分组块...")
        
        log_dir = Path(state.get("log_dir", ""))
        blocks = state.get("blocks", [])
        
        # 保存输入到log目录
        input_data = {
            "blocks_count": len(blocks),
            "node": "group_blocks"
        }
        input_file = log_dir / "group_blocks_input.json"
        with open(input_file, "w", encoding="utf-8") as f:
            json.dump(input_data, f, ensure_ascii=False, indent=2)
        
        grouped_blocks = {}
        for block in blocks:
            block_type = block.get("blockType", "DescriptiveText")
            if block_type not in grouped_blocks:
                grouped_blocks[block_type] = []
            grouped_blocks[block_type].append(block)
        
        # 保存输出到log目录
        output_data = {
            "grouped_blocks_summary": {
                k: len(v) for k, v in grouped_blocks.items()
            }
        }
        output_file = log_dir / "group_blocks_output.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(output_data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"✓ [块分组] 输入已保存到: {input_file}")
        logger.info(f"✓ [块分组] 输出已保存到: {output_file}")
        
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
        import json
        import time
        from datetime import datetime
        from pathlib import Path
        
        grouped_blocks = state.get("grouped_blocks", {})
        analysis_result = state.get("analysis_result", {})
        file_path = state.get("file_path", "")
        tmp_dir = Path(state.get("tmp_dir", ""))
        log_dir = Path(state.get("log_dir", ""))
        
        # 保存输入到log目录
        input_data = {
            "grouped_blocks_summary": {
                k: len(v) for k, v in grouped_blocks.items()
            },
            "node": "generate"
        }
        input_file = log_dir / "generate_input.json"
        with open(input_file, "w", encoding="utf-8") as f:
            json.dump(input_data, f, ensure_ascii=False, indent=2)
        
        generated_scripts = {}
        agent_outputs = {}
        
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
                # 保存Agent输入到log目录
                agent_input = {
                    "block_type": block_type,
                    "blocks_count": len(blocks),
                    "blocks_summary": [
                        {
                            "id": b.get("id"),
                            "start_line": b.get("start_line"),
                            "end_line": b.get("end_line")
                        }
                        for b in blocks[:5]  # 只保存前5个块的摘要
                    ]
                }
                agent_input_file = log_dir / f"{block_type.lower()}_agent_input.json"
                with open(agent_input_file, "w", encoding="utf-8") as f:
                    json.dump(agent_input, f, ensure_ascii=False, indent=2)
                
                # 调用Agent生成脚本（传入块列表）
                generated_code = agent.generate(
                    analysis_result,
                    blocks=blocks,
                    block_type=block_type,
                    file_path=file_path
                )
                
                # 保存脚本到tmp目录
                script_filename = f"{block_type.lower()}_script.py"
                script_path = tmp_dir / script_filename
                
                with open(script_path, "w", encoding="utf-8") as f:
                    f.write(generated_code)
                
                # 保存Agent输出到log目录
                agent_output = {
                    "block_type": block_type,
                    "script_path": str(script_path),
                    "code_length": len(generated_code),
                    "code_preview": generated_code[:500]  # 保存前500字符作为预览
                }
                agent_output_file = log_dir / f"{block_type.lower()}_agent_output.json"
                with open(agent_output_file, "w", encoding="utf-8") as f:
                    json.dump(agent_output, f, ensure_ascii=False, indent=2)
                
                generated_scripts[block_type] = str(script_path)
                agent_outputs[block_type] = agent_output
                
                logger.info(f"✓ [{agent_name}] 输入已保存到: {agent_input_file}")
                logger.info(f"✓ [{agent_name}] 输出已保存到: {agent_output_file}")
                logger.info(f"✓ [{agent_name}] 脚本已保存到: {script_path}")
                
            except Exception as e:
                logger.error(f"✗ [{agent_name}] 生成脚本失败: {e}", exc_info=True)
                raise
        
        # 保存总体输出到log目录
        output_data = {
            "generated_scripts_count": len(generated_scripts),
            "generated_scripts": generated_scripts,
            "agent_outputs": agent_outputs
        }
        output_file = log_dir / "generate_output.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(output_data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"✓ [生成] 输入已保存到: {input_file}")
        logger.info(f"✓ [生成] 输出已保存到: {output_file}")
        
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
        import json
        from pathlib import Path
        from .core.tools.script_merger import merge_scripts
        
        logger.info("🔗 [脚本合并] 开始合并脚本...")
        
        tmp_dir = Path(state.get("tmp_dir", ""))
        log_dir = Path(state.get("log_dir", ""))
        generated_scripts = state.get("generated_scripts", {})
        blocks = state.get("blocks", [])
        
        # 保存输入到log目录
        input_data = {
            "generated_scripts": generated_scripts,
            "blocks_count": len(blocks),
            "node": "merge"
        }
        input_file = log_dir / "merge_input.json"
        with open(input_file, "w", encoding="utf-8") as f:
            json.dump(input_data, f, ensure_ascii=False, indent=2)
        
        if not generated_scripts:
            logger.warning("⚠️ [脚本合并] 没有生成的脚本，跳过合并")
            state["merged_code"] = ""
            state["generated_code"] = ""
            state["next_step"] = "validate"
            return state
        
        try:
            # 获取split_block脚本路径
            split_block_script_path = state.get("split_block_script_path", "")
            if not split_block_script_path:
                logger.error("✗ [脚本合并] 未找到split_block脚本路径")
                raise ValueError("split_block_script_path未设置")
            
            # 合并脚本（传入split_block脚本路径，不再需要blocks_json_path）
            merged_code = merge_scripts(generated_scripts, split_block_script_path)
            
            # 保存合并后的代码到tmp目录
            merged_code_path = tmp_dir / "merged_converter.py"
            with open(merged_code_path, "w", encoding="utf-8") as f:
                f.write(merged_code)
            
            # 保存输出到log目录
            output_data = {
                "merged_code_path": str(merged_code_path),
                "code_length": len(merged_code),
                "code_preview": merged_code[:500]  # 保存前500字符作为预览
            }
            output_file = log_dir / "merge_output.json"
            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(output_data, f, ensure_ascii=False, indent=2)
            
            logger.info(f"✓ [脚本合并] 输入已保存到: {input_file}")
            logger.info(f"✓ [脚本合并] 输出已保存到: {output_file}")
            logger.info(f"✓ [脚本合并] 合并后的代码已保存到: {merged_code_path}")
            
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
        import json
        from pathlib import Path
        
        logger.info("✅ [验证 Agent] 开始验证生成的代码...")
        
        log_dir = Path(state.get("log_dir", ""))
        generated_code = state["generated_code"]
        file_path = state["file_path"]
        
        # 保存输入到log目录
        input_data = {
            "file_path": file_path,
            "code_length": len(generated_code),
            "code_preview": generated_code[:500],  # 保存前500字符作为预览
            "node": "validate"
        }
        input_file = log_dir / "validate_input.json"
        with open(input_file, "w", encoding="utf-8") as f:
            json.dump(input_data, f, ensure_ascii=False, indent=2)
        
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
            
            # 保存输出到log目录
            output_file = log_dir / "validate_output.json"
            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(validation_result, f, ensure_ascii=False, indent=2)
            
            logger.info(f"✓ [验证 Agent] 输入已保存到: {input_file}")
            logger.info(f"✓ [验证 Agent] 输出已保存到: {output_file}")
            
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

