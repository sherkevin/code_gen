"""
LLM包装器：自动记录所有LLM调用
"""
from typing import List, Optional, Dict, Any, Iterator
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import BaseMessage
from langchain_core.outputs import LLMResult, ChatGeneration
from langchain_core.callbacks import CallbackManagerForLLMRun

from .conversation_logger import ConversationLogger


class LoggingLLMWrapper(BaseChatModel):
    """LLM包装器，自动记录所有调用"""
    
    def __init__(self, llm: BaseChatModel, logger: ConversationLogger, agent_name: str = "Unknown"):
        """
        初始化LLM包装器
        
        Args:
            llm: 底层的LLM实例
            logger: 对话记录器
            agent_name: Agent名称
        """
        super().__init__()
        self.llm = llm
        self.logger = logger
        self.agent_name = agent_name
    
    def _generate(
        self,
        messages: List[BaseMessage],
        stop: Optional[List[str]] = None,
        run_manager: Optional[CallbackManagerForLLMRun] = None,
        **kwargs
    ) -> LLMResult:
        """生成响应（内部方法）"""
        return self.llm._generate(messages, stop=stop, run_manager=run_manager, **kwargs)
    
    def invoke(self, messages: List[BaseMessage], config: Optional[Dict] = None, **kwargs):
        """
        调用LLM并记录对话
        
        Args:
            messages: 消息列表
            config: 配置字典
            **kwargs: 其他参数
            
        Returns:
            LLM响应
        """
        # 调用底层LLM
        response = self.llm.invoke(messages, config=config, **kwargs)
        
        # 记录对话
        if self.logger:
            response_content = response.content if hasattr(response, "content") else str(response)
            
            # 提取元数据
            metadata = {}
            if hasattr(response, "response_metadata"):
                metadata.update(response.response_metadata)
            
            self.logger.log_llm_call(
                agent_name=self.agent_name,
                messages=messages,
                response=response_content,
                metadata=metadata
            )
        
        return response
    
    @property
    def _llm_type(self) -> str:
        """返回LLM类型"""
        return f"LoggingWrapper({self.llm._llm_type})"
    
    def _stream(
        self,
        messages: List[BaseMessage],
        stop: Optional[List[str]] = None,
        run_manager: Optional[CallbackManagerForLLMRun] = None,
        **kwargs
    ) -> Iterator[ChatGeneration]:
        """流式生成（暂不支持记录）"""
        return self.llm._stream(messages, stop=stop, run_manager=run_manager, **kwargs)

