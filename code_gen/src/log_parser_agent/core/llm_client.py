"""
LLM 客户端封装，用于 LangGraph 集成多个提供商 (chrisapi, aliyun 等)
"""
import os
import tomli
from typing import Optional, Dict, Any
from langchain_core.language_models import BaseChatModel
from langchain_openai import ChatOpenAI

# 启用LLM缓存以减少重复调用
try:
    # 尝试不同的导入路径（不同版本的langchain可能有不同的路径）
    try:
        from langchain.globals import set_llm_cache
        from langchain.cache import InMemoryCache
        set_llm_cache(InMemoryCache())
    except ImportError:
        try:
            from langchain.cache import InMemoryCache
            from langchain import set_llm_cache
            set_llm_cache(InMemoryCache())
        except ImportError:
            # 如果缓存不可用，跳过缓存设置
            pass
except Exception:
    # 如果缓存设置失败，继续执行（不影响主要功能）
    pass


def load_llm_config(config_path: Optional[str] = None) -> Dict[str, Any]:
    """加载 LLM 配置文件"""
    if config_path is None:
        # 从当前文件位置找到项目根目录
        # __file__ 位于: src/log_parser_agent/core/llm_client.py
        # 需要向上3级到项目根目录，然后进入 config/
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # 向上3级: core -> log_parser_agent -> src -> 项目根
        project_root = os.path.dirname(os.path.dirname(os.path.dirname(current_dir)))
        config_path = os.path.join(project_root, "config", "llm_config.toml")
    
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"配置文件未找到: {config_path}")
    
    with open(config_path, "rb") as f:
        config = tomli.load(f)
    
    return config


def create_llm(config_path: Optional[str] = None) -> BaseChatModel:
    """
    创建 LangChain 兼容的 LLM 客户端

    Args:
        config_path: 配置文件路径，如果为 None 则使用默认路径

    Returns:
        LangChain ChatModel 实例
    """
    config = load_llm_config(config_path)

    # 根据配置动态获取提供商配置
    model_provider = config.get("model_provider", "chrisapi")  # 默认保持向后兼容
    provider_config = config.get("model_providers", {}).get(model_provider, {})

    if not provider_config:
        raise ValueError(f"未找到 {model_provider} 配置")

    api_key = provider_config.get("API_KEY")
    base_url = provider_config.get("base_url")
    model_name = config.get("model", "gpt-5")

    if not api_key:
        raise ValueError("API_KEY 未配置")

    # 使用 ChatOpenAI 兼容 OpenAI API 格式
    # 增加超时时间：代码生成任务可能需要较长时间，特别是生成大量代码时
    llm = ChatOpenAI(
        model=model_name,
        api_key=api_key,
        base_url=base_url,
        temperature=0.7,
        timeout=180,  # 增加到3分钟，因为代码生成可能需要较长时间
    )

    return llm


def test_llm_connection(config_path: Optional[str] = None) -> bool:
    """
    测试 LLM 连接
    
    Args:
        config_path: 配置文件路径
        
    Returns:
        连接是否成功
    """
    try:
        llm = create_llm(config_path)
        response = llm.invoke("Hello, please respond with 'OK' if you can see this message.")
        print(f"LLM 测试响应: {response.content}")
        return True
    except Exception as e:
        print(f"LLM 连接测试失败: {e}")
        return False


if __name__ == "__main__":
    # 测试 LLM 连接
    print("正在测试 LLM 连接...")
    success = test_llm_connection()
    if success:
        print("✓ LLM 连接测试成功")
    else:
        print("✗ LLM 连接测试失败")

