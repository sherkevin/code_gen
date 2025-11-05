"""
对话记忆系统：追踪对话历史和相似日志格式的成功模式
"""
import json
import os
from typing import Dict, List, Any, Optional
from datetime import datetime


class ConversationMemory:
    """对话记忆类"""
    
    def __init__(self, storage_path: Optional[str] = None):
        """
        初始化记忆系统
        
        Args:
            storage_path: 持久化存储路径（JSON 文件）
        """
        self.storage_path = storage_path
        self.memory = {
            "conversations": [],
            "successful_patterns": [],
            "file_formats": {},
        }
        
        if storage_path and os.path.exists(storage_path):
            self.load()
    
    def add_conversation(self, role: str, content: str, metadata: Optional[Dict[str, Any]] = None):
        """
        添加对话记录
        
        Args:
            role: 角色（user, assistant, system）
            content: 内容
            metadata: 元数据
        """
        entry = {
            "timestamp": datetime.now().isoformat(),
            "role": role,
            "content": content,
            "metadata": metadata or {},
        }
        self.memory["conversations"].append(entry)
        
        # 限制对话历史长度
        if len(self.memory["conversations"]) > 100:
            self.memory["conversations"] = self.memory["conversations"][-100:]
    
    def add_successful_pattern(self, pattern_type: str, file_format: str, code_snippet: str):
        """
        添加成功的解析模式
        
        Args:
            pattern_type: 模式类型（key_value, tabular, etc.）
            file_format: 文件格式描述
            code_snippet: 成功的代码片段
        """
        pattern = {
            "timestamp": datetime.now().isoformat(),
            "pattern_type": pattern_type,
            "file_format": file_format,
            "code_snippet": code_snippet,
        }
        self.memory["successful_patterns"].append(pattern)
        
        # 限制成功模式数量
        if len(self.memory["successful_patterns"]) > 50:
            self.memory["successful_patterns"] = self.memory["successful_patterns"][-50:]
    
    def get_similar_patterns(self, pattern_type: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        获取相似的成功模式
        
        Args:
            pattern_type: 模式类型
            limit: 返回数量限制
            
        Returns:
            相似模式列表
        """
        similar = [
            p for p in self.memory["successful_patterns"]
            if p["pattern_type"] == pattern_type
        ]
        return similar[-limit:]  # 返回最近的
    
    def add_file_format_info(self, file_path: str, format_info: Dict[str, Any]):
        """
        添加文件格式信息
        
        Args:
            file_path: 文件路径
            format_info: 格式信息
        """
        file_key = os.path.basename(file_path)
        self.memory["file_formats"][file_key] = {
            "timestamp": datetime.now().isoformat(),
            "path": file_path,
            "info": format_info,
        }
    
    def get_file_format_info(self, file_path: str) -> Optional[Dict[str, Any]]:
        """
        获取文件格式信息
        
        Args:
            file_path: 文件路径
            
        Returns:
            格式信息或 None
        """
        file_key = os.path.basename(file_path)
        return self.memory["file_formats"].get(file_key)
    
    def get_recent_conversations(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        获取最近的对话记录
        
        Args:
            limit: 返回数量限制
            
        Returns:
            对话记录列表
        """
        return self.memory["conversations"][-limit:]
    
    def save(self):
        """保存记忆到文件"""
        if self.storage_path:
            try:
                with open(self.storage_path, "w", encoding="utf-8") as f:
                    json.dump(self.memory, f, ensure_ascii=False, indent=2)
            except Exception as e:
                print(f"保存记忆失败: {e}")
    
    def load(self):
        """从文件加载记忆"""
        if self.storage_path and os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, "r", encoding="utf-8") as f:
                    self.memory = json.load(f)
            except Exception as e:
                print(f"加载记忆失败: {e}")
                self.memory = {
                    "conversations": [],
                    "successful_patterns": [],
                    "file_formats": {},
                }
    
    def clear(self):
        """清空记忆"""
        self.memory = {
            "conversations": [],
            "successful_patterns": [],
            "file_formats": {},
        }
        if self.storage_path and os.path.exists(self.storage_path):
            try:
                os.remove(self.storage_path)
            except Exception:
                pass

