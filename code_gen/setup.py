"""
安装配置文件
"""
from setuptools import setup, find_packages

setup(
    name="log-parser-agent",
    version="1.0.0",
    description="日志解析代码生成器 Agent 系统",
    author="SMEE",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[
        "langchain>=0.1.0",
        "langchain-openai>=0.1.0",
        "langgraph>=0.0.40",
        "tomli>=2.0.1; python_version < '3.11'",
        "typing-extensions>=4.8.0",
        "openai>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "log-parser-agent=log_parser_agent.cli:main",
            "critic=log_parser_agent.critic_cli:main",
        ],
    },
)

