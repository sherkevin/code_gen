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
        # 先调用父类初始化（不传递参数，避免 Pydantic 验证问题）
        super().__init__()
        
        # 使用 object.__setattr__ 绕过 Pydantic 的字段验证
        # 这样可以安全地设置自定义字段，而不会触发 Pydantic 的验证
        object.__setattr__(self, 'llm', llm)
        object.__setattr__(self, 'logger', logger)
        object.__setattr__(self, 'agent_name', agent_name)
    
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
            # 提取响应内容，确保是字符串类型
            if hasattr(response, "content"):
                content = response.content
                if isinstance(content, str):
                    response_content = content
                elif isinstance(content, list):
                    # 如果是列表，转换为字符串
                    response_content = "\n".join(str(item) for item in content)
                else:
                    response_content = str(content)
            else:
                response_content = str(response)
            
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
    
    def bind_tools(self, tools, **kwargs):
        """
        绑定工具到LLM（转发到底层LLM）
        
        Args:
            tools: 工具列表
            **kwargs: 其他参数
            
        Returns:
            绑定工具后的LLM实例
        """
        # 转发到底层LLM的bind_tools方法
        bound_llm = self.llm.bind_tools(tools, **kwargs)
        # 创建一个新的包装器，包装绑定后的LLM
        return LoggingLLMWrapper(bound_llm, self.logger, self.agent_name)
    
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

