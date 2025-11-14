"""
GAN架构的迭代优化Workflow测试

测试完整的GAN工作流程：
1. Generator生成初始代码
2. Critic评估代码质量并给出评分和反馈
3. 如果评分未达到阈值，Generator根据反馈优化代码
4. 重复步骤2-3，直到评分达到阈值或达到最大迭代次数

使用方法：
    python test/roll_test.py
    pytest test/roll_test.py -v
"""
import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
_current_dir = Path(__file__).resolve().parent
_project_root = _current_dir.parent / "code_gen"
_code_gen_src = _project_root / "src"
if str(_code_gen_src) not in sys.path:
    sys.path.insert(0, str(_code_gen_src))

from log_parser_agent.core.llm_client import create_llm
from log_parser_agent.core.agents import (
    AnalyzerAgent, RouterAgent, TabularAgent, KVAgent, DescriptionAgent
)
from log_parser_agent.core.agents.critic_agent import CriticAgent
from log_parser_agent.core.workflows.gan_workflow import create_gan_workflow, GANState
from log_parser_agent.core.tools.conversation_logger import ConversationLogger
from log_parser_agent.core.tools.llm_wrapper import LoggingLLMWrapper
from log_parser_agent.core.utils.path_utils import (
    get_project_root,
    get_converter_path,
    get_config_path
)
from log_parser_agent.core.utils.logger import setup_logger, get_logger
import logging


def main():
    """主测试函数"""
    # 设置日志
    logger = setup_logger(
        name="roll_test",
        log_level=logging.INFO,
        console_level=logging.INFO
    )
    
    logger.info("=" * 80)
    logger.info("  GAN架构迭代优化Workflow测试")
    logger.info("=" * 80)
    
    # 测试文件
    test_file = "data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt"
    test_file_path = _project_root / test_file
    
    if not test_file_path.exists():
        logger.error(f"测试文件不存在: {test_file}")
        return 1
    
    logger.info(f"使用测试文件: {test_file}")
    
    # 确定输出路径
    output_path = get_converter_path(str(test_file_path))
    logger.info(f"输出路径: {output_path}")
    
    # 初始化LLM
    try:
        config_path = str(get_config_path())
        base_llm = create_llm(config_path)
        logger.info("✓ LLM初始化成功")
    except Exception as e:
        logger.error(f"✗ LLM初始化失败: {e}")
        return 1
    
    # 初始化对话记录器
    conversation_logger = ConversationLogger()
    
    # 为每个Agent创建带日志记录的LLM包装器
    analyzer_llm = LoggingLLMWrapper(base_llm, conversation_logger, "AnalyzerAgent")
    router_llm = LoggingLLMWrapper(base_llm, conversation_logger, "RouterAgent")
    tabular_llm = LoggingLLMWrapper(base_llm, conversation_logger, "TabularAgent")
    kv_llm = LoggingLLMWrapper(base_llm, conversation_logger, "KVAgent")
    description_llm = LoggingLLMWrapper(base_llm, conversation_logger, "DescriptionAgent")
    critic_llm = LoggingLLMWrapper(base_llm, conversation_logger, "CriticAgent")
    
    # 初始化Agents
    analyzer = AnalyzerAgent(analyzer_llm)
    router = RouterAgent(router_llm)
    tabular_agent = TabularAgent(tabular_llm, None)
    kv_agent = KVAgent(kv_llm, None)
    description_agent = DescriptionAgent(description_llm, None)
    critic = CriticAgent(critic_llm, threshold=80.0)
    
    # 创建GAN Workflow
    workflow = create_gan_workflow(
        analyzer=analyzer,
        router=router,
        tabular_agent=tabular_agent,
        kv_agent=kv_agent,
        description_agent=description_agent,
        critic=critic,
        memory=None,
        max_iterations=5,
        threshold=80.0
    )
    
    # 初始化状态
    initial_state = GANState(
        file_path=str(test_file_path),
        output_path=str(output_path),
        routing_result={},
        analysis_result={},
        generated_code="",
        critic_score=0.0,
        critic_feedback="",
        feedback_file_path="",
        iteration=0,
        max_iterations=5,
        threshold=80.0,
        meets_threshold=False,
        previous_code="",
        previous_score=0.0,
        messages=[],
        next_step="analyze",
    )
    
    # 执行工作流
    logger.info("开始执行GAN Workflow...")
    try:
        config = {"recursion_limit": 100}  # 增加递归限制以支持多次迭代
        final_state = workflow.invoke(initial_state, config=config)  # type: ignore[arg-type]
        
        # 显示结果
        logger.info("=" * 80)
        logger.info("  GAN Workflow执行完成")
        logger.info("=" * 80)
        logger.info(f"最终评分: {final_state.get('critic_score', 0):.1f}")
        logger.info(f"总迭代次数: {final_state.get('iteration', 0)}")
        logger.info(f"是否达到阈值: {final_state.get('meets_threshold', False)}")
        logger.info(f"输出文件: {final_state.get('output_path', '')}")
        
        # 保存对话记录
        log_file = _project_root / "log" / f"roll_test_{test_file_path.stem}.log"
        conversation_logger.save(str(log_file))
        logger.info(f"对话记录已保存到: {log_file}")
        
        return 0
        
    except Exception as e:
        logger.error(f"✗ Workflow执行失败: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    exit(main())

