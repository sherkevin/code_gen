"""
对话记录工具：记录Agent与LLM的对话历史
"""
import os
import json
from datetime import datetime
from typing import List, Dict, Any, Optional
from pathlib import Path
from langchain_core.messages import BaseMessage


class ConversationLogger:
    """对话记录器"""
    
    def __init__(self, log_dir: str = "log"):
        """
        初始化对话记录器
        
        Args:
            log_dir: 日志目录路径
        """
        self.log_dir = log_dir
        self.conversations: List[Dict[str, Any]] = []
        
        # 确保日志目录存在
        if not os.path.exists(log_dir):
            os.makedirs(log_dir, exist_ok=True)
    
    def log_llm_call(
        self,
        agent_name: str,
        messages: List[BaseMessage],
        response: str,
        metadata: Optional[Dict[str, Any]] = None
    ):
        """
        记录一次LLM调用
        
        Args:
            agent_name: Agent名称（如 "AnalyzerAgent", "TabularAgent"）
            messages: 发送给LLM的消息列表
            response: LLM的响应内容
            metadata: 额外的元数据（如耗时、token数等）
        """
        conversation_entry = {
            "timestamp": datetime.now().isoformat(),
            "agent": agent_name,
            "messages": [
                {
                    "type": msg.__class__.__name__,
                    "content": msg.content if hasattr(msg, "content") else str(msg)
                }
                for msg in messages
            ],
            "response": response,
            "metadata": metadata or {}
        }
        
        self.conversations.append(conversation_entry)
    
    def save(self, file_path: str):
        """
        保存对话记录到文件
        
        Args:
            file_path: 保存的文件路径
        """
        try:
            # 确保目录存在
            log_file_dir = os.path.dirname(file_path)
            if log_file_dir and not os.path.exists(log_file_dir):
                os.makedirs(log_file_dir, exist_ok=True)
            
            # 保存为JSON格式
            log_data = {
                "total_conversations": len(self.conversations),
                "conversations": self.conversations
            }
            
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(log_data, f, ensure_ascii=False, indent=2)
            
            return True
        except Exception as e:
            import logging
            logger = logging.getLogger(__name__)
            logger.warning(f"⚠️ [对话记录] 保存失败: {e}", exc_info=True)
            return False
    
    def get_log_file_path(self, input_file_path: str) -> str:
        """
        根据输入文件路径生成日志文件路径
        
        Args:
            input_file_path: 输入文件路径
            
        Returns:
            日志文件路径
        """
        # 提取文件名（不含扩展名）
        input_path = Path(input_file_path)
        file_stem = input_path.stem
        
        # 生成时间戳（格式：YYYYMMDD_HHMMSS）
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 生成日志文件名：{filename}_{timestamp}.log
        log_filename = f"{file_stem}_{timestamp}.log"
        
        # 返回完整路径
        return os.path.join(self.log_dir, log_filename)
    
    def clear(self):
        """清空当前会话的对话记录"""
        self.conversations = []

