#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基于LangChain和通义千问的智能体对话程序
最小可运行版本
"""

import os
import sys
from typing import List, Dict, Any
from dotenv import load_dotenv
from rich.console import Console
from rich.prompt import Prompt
from rich.panel import Panel
from rich.markdown import Markdown

# 加载环境变量
load_dotenv()

# 初始化Rich控制台
console = Console()

class QwenChatAgent:
    """基于通义千问的智能体"""
    
    def __init__(self):
        """初始化智能体"""
        self.api_key = os.getenv('DASHSCOPE_API_KEY')
        self.model_name = os.getenv('QWEN_MODEL', 'qwen-turbo')
        self.conversation_history: List[Dict[str, str]] = []
        
        # 检查API密钥
        if not self.api_key or self.api_key == 'YOUR_API_KEY':
            console.print("[red]❌ 错误：请在.env文件中设置有效的DASHSCOPE_API_KEY[/red]")
            console.print("[yellow]请访问 https://dashscope.console.aliyun.com/ 申请API Key[/yellow]")
            sys.exit(1)
        
        # 初始化LangChain组件
        self._init_langchain()
    
    def _init_langchain(self):
        """初始化LangChain组件"""
        try:
            from langchain_community.llms import Tongyi
            from langchain.schema import HumanMessage, SystemMessage
            
            # 初始化通义千问模型
            self.llm = Tongyi(
                dashscope_api_key=self.api_key,
                model_name=self.model_name,
                temperature=0.7,
                top_p=0.8,
                max_tokens=2000
            )
            
            # 设置系统提示
            self.system_message = "你是一个友好、有帮助的AI助手。请用中文回答用户的问题，提供准确、有用的信息。"
            
            console.print(f"[green]✅ 智能体初始化成功，使用模型：{self.model_name}[/green]")
            
        except ImportError as e:
            console.print(f"[red]❌ 导入错误：{e}[/red]")
            console.print("[yellow]请确保已安装所有依赖：pip install -r requirements.txt[/yellow]")
            sys.exit(1)
        except Exception as e:
            console.print(f"[red]❌ 初始化失败：{e}[/red]")
            sys.exit(1)
    
    def chat(self, user_input: str) -> str:
        """与智能体对话"""
        try:
            # 构建对话历史
            messages = [self.system_message]
            
            # 添加历史对话
            for msg in self.conversation_history[-5:]:  # 只保留最近5轮对话
                messages.append(f"用户：{msg['user']}")
                messages.append(f"助手：{msg['assistant']}")
            
            # 添加当前用户输入
            messages.append(f"用户：{user_input}")
            
            # 调用模型
            prompt = "\n".join(messages)
            response = self.llm.invoke(prompt)
            
            # 保存对话历史
            self.conversation_history.append({
                'user': user_input,
                'assistant': response
            })
            
            return response
            
        except Exception as e:
            return f"抱歉，处理您的请求时出现错误：{str(e)}"
    
    def clear_history(self):
        """清空对话历史"""
        self.conversation_history.clear()
        console.print("[yellow]📝 对话历史已清空[/yellow]")

def show_welcome():
    """显示欢迎信息"""
    welcome_text = """
# 🤖 通义千问智能体对话系统

欢迎使用基于LangChain和通义千问的智能体！

## 可用命令：
- 直接输入文字进行对话
- `/clear` - 清空对话历史
- `/help` - 显示帮助信息
- `/quit` 或 `/exit` - 退出程序

现在开始对话吧！
    """
    
    console.print(Panel(Markdown(welcome_text), title="欢迎", border_style="blue"))

def show_help():
    """显示帮助信息"""
    help_text = """
## 📖 使用说明

### 基本对话
直接输入您想说的话，AI会回复您。

### 特殊命令
- `/clear` - 清空对话历史，开始新对话
- `/help` - 显示此帮助信息
- `/quit` 或 `/exit` - 退出程序

### 提示
- 支持多轮对话，AI会记住前面的对话内容
- 如果回复不理想，可以换个方式提问
- 使用`/clear`可以重置对话上下文
    """
    
    console.print(Panel(Markdown(help_text), title="帮助", border_style="green"))

def main():
    """主程序"""
    # 显示欢迎信息
    show_welcome()
    
    # 初始化智能体
    agent = QwenChatAgent()
    
    # 主对话循环
    while True:
        try:
            # 获取用户输入
            user_input = Prompt.ask("\n[bold blue]你[/bold blue]", default="")
            
            # 处理特殊命令
            if user_input.lower() in ['/quit', '/exit']:
                console.print("[yellow]👋 再见！[/yellow]")
                break
            elif user_input.lower() == '/clear':
                agent.clear_history()
                continue
            elif user_input.lower() == '/help':
                show_help()
                continue
            elif not user_input.strip():
                continue
            
            # 显示AI思考状态
            with console.status("[bold green]AI正在思考..."):
                response = agent.chat(user_input)
            
            # 显示AI回复
            console.print(Panel(
                Markdown(response), 
                title="🤖 AI助手", 
                border_style="cyan"
            ))
            
        except KeyboardInterrupt:
            console.print("\n[yellow]👋 程序已退出[/yellow]")
            break
        except Exception as e:
            console.print(f"[red]❌ 发生错误：{e}[/red]")

if __name__ == "__main__":
    main()