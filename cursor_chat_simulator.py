#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cursor Chat功能模拟器 - 使用OpenAI API
用于在自动化脚本中实现类似Cursor的AI代码助手功能
"""

import os
import sys
import json
import argparse
import glob
try:
    import readline
except ImportError:
    # readline在某些环境中不可用，但不影响基本功能
    readline = None
from typing import List, Dict, Optional, Any
from pathlib import Path
from datetime import datetime

try:
    import openai
    from openai import OpenAI
except ImportError:
    print("请安装OpenAI库: pip install openai")
    sys.exit(1)

try:
    import colorama
    from colorama import Fore, Back, Style
    colorama.init()
except ImportError:
    # 如果没有colorama，使用空字符串
    class Fore:
        RED = GREEN = YELLOW = BLUE = MAGENTA = CYAN = WHITE = RESET = ""
    class Style:
        BRIGHT = DIM = RESET_ALL = ""


class CursorChatSimulator:
    """模拟Cursor Chat功能的AI助手"""
    
    def __init__(self, api_key: str = None, model: str = "glm-4.5", base_url: str = None, work_dir: str = None):
        """
        初始化AI助手
        
        Args:
            api_key: API密钥
            model: 使用的模型名称
            base_url: API基础URL（用于自定义API端点）
            work_dir: 工作目录（用于相对路径解析）
        """
        # 支持多种API密钥环境变量
        self.api_key = api_key or os.getenv("GLM_API_KEY") or os.getenv("DEEPSEEK_API_KEY") or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("请设置GLM_API_KEY、DEEPSEEK_API_KEY或OPENAI_API_KEY环境变量或传入api_key参数")
        
        self.model = model
        # 如果未指定base_url，使用GLM默认配置
        if base_url is None:
            self.base_url = "https://open.bigmodel.cn/api/paas/v4"
        else:
            self.base_url = base_url
        
        # 初始化OpenAI客户端（兼容GLM API）
        client_kwargs = {
            "api_key": self.api_key,
            "timeout": 120.0  # 设置120秒超时，适应慢速模型如GLM-4.5
        }
        if self.base_url:
            client_kwargs["base_url"] = self.base_url
        
        self.client = OpenAI(**client_kwargs)
        
        # 工作目录（用于相对路径解析）
        self.work_dir = work_dir or os.getcwd()
        
        # 对话历史
        self.conversation_history: List[Dict[str, str]] = []
        
        # 当前工作目录的文件上下文
        self.file_context: Dict[str, str] = {}
        
        # 系统提示词
        self.system_prompt = """你是一个专业的代码助手，类似于Cursor AI编辑器的Chat功能。
你的主要任务是：
1. 帮助用户分析和理解代码
2. 提供代码改进建议
3. 生成新的代码片段
4. 解决编程问题
5. 解释技术概念

请始终：
- 提供准确、有用的回答
- 使用清晰的代码示例
- 考虑代码的最佳实践
- 用中文回答（除非用户特别要求其他语言）
"""
    
    def load_file_context(self, file_path: str) -> bool:
        """
        加载文件内容到上下文中
        
        Args:
            file_path: 文件路径（支持相对路径）
            
        Returns:
            是否成功加载
        """
        try:
            # 如果是相对路径，基于工作目录解析
            if not os.path.isabs(file_path):
                file_path = os.path.join(self.work_dir, file_path)
            
            path = Path(file_path)
            if not path.exists():
                print(f"{Fore.RED}错误: 文件 {file_path} 不存在{Style.RESET_ALL}")
                return False
            
            if path.is_dir():
                print(f"{Fore.RED}错误: {file_path} 是目录，不是文件{Style.RESET_ALL}")
                return False
            
            # 只读取文本文件
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    self.file_context[str(path)] = content
                    # print(f"{Fore.GREEN}已加载文件: {file_path}{Style.RESET_ALL}")  # 静默加载
                    return True
            except UnicodeDecodeError:
                # 尝试其他编码
                encodings = ['gbk', 'gb2312', 'latin-1']
                for encoding in encodings:
                    try:
                        with open(path, 'r', encoding=encoding) as f:
                            content = f.read()
                            self.file_context[str(path)] = content
                            # print(f"{Fore.GREEN}已加载文件: {file_path} (编码: {encoding}){Style.RESET_ALL}")  # 静默加载
                            return True
                    except UnicodeDecodeError:
                        continue
                
                print(f"{Fore.RED}错误: 无法读取文件 {file_path}，编码不支持{Style.RESET_ALL}")
                return False
                
        except Exception as e:
            print(f"{Fore.RED}加载文件时出错: {e}{Style.RESET_ALL}")
            return False
    
    def load_multiple_files(self, file_paths: List[str]) -> int:
        """
        加载多个文件到上下文中，支持通配符
        
        Args:
            file_paths: 文件路径列表（支持通配符）
            
        Returns:
            成功加载的文件数量
        """
        loaded_count = 0
        all_files = []
        
        # 处理每个路径，展开通配符
        for file_pattern in file_paths:
            file_pattern = file_pattern.strip()
            if not file_pattern:
                continue
                
            # 如果是相对路径，基于工作目录解析
            if not os.path.isabs(file_pattern):
                file_pattern = os.path.join(self.work_dir, file_pattern)
                
            # 检查是否包含通配符
            if '*' in file_pattern or '?' in file_pattern or '[' in file_pattern:
                # 使用glob展开通配符
                matched_files = glob.glob(file_pattern)
                if matched_files:
                    all_files.extend(matched_files)
                    # print(f"{Fore.CYAN}通配符 '{file_pattern}' 匹配到 {len(matched_files)} 个文件{Style.RESET_ALL}")  # 静默加载
                else:
                    # print(f"{Fore.YELLOW}通配符 '{file_pattern}' 没有匹配到任何文件{Style.RESET_ALL}")  # 静默加载
                    pass
            else:
                # 普通文件路径
                all_files.append(file_pattern)
        
        # 去重并加载文件
        unique_files = list(set(all_files))
        for file_path in unique_files:
            if self.load_file_context(file_path):
                loaded_count += 1
        
        # 静默加载，不输出统计信息
        # if loaded_count > 0:
        #     print(f"{Fore.GREEN}总共成功加载了 {loaded_count} 个文件{Style.RESET_ALL}")
        # else:
        #     print(f"{Fore.YELLOW}没有成功加载任何文件{Style.RESET_ALL}")
        
        return loaded_count
    
    def load_directory_context(self, dir_path: str, extensions: List[str] = None) -> int:
        """
        加载目录中的代码文件到上下文
        
        Args:
            dir_path: 目录路径（支持相对路径）
            extensions: 要加载的文件扩展名列表
            
        Returns:
            成功加载的文件数量
        """
        if extensions is None:
            extensions = ['.py', '.js', '.ts', '.java', '.cpp', '.c', '.h', '.go', '.rs', '.rb', '.php']
        
        # 如果是相对路径，基于工作目录解析
        if not os.path.isabs(dir_path):
            dir_path = os.path.join(self.work_dir, dir_path)
        
        path = Path(dir_path)
        if not path.exists() or not path.is_dir():
            print(f"{Fore.RED}错误: 目录 {dir_path} 不存在{Style.RESET_ALL}")
            return 0
        
        loaded_count = 0
        for ext in extensions:
            for file_path in path.rglob(f"*{ext}"):
                if self.load_file_context(str(file_path)):
                    loaded_count += 1
        
        print(f"{Fore.GREEN}总共加载了 {loaded_count} 个文件{Style.RESET_ALL}")
        return loaded_count
    
    def load_multiple_directories(self, dir_paths: List[str], extensions: List[str] = None) -> int:
        """
        加载多个目录到上下文中
        
        Args:
            dir_paths: 目录路径列表
            extensions: 文件扩展名列表，默认为常见的代码文件类型
            
        Returns:
            成功加载的文件总数
        """
        total_loaded = 0
        
        if not dir_paths:
            print(f"{Fore.YELLOW}没有指定目录路径{Style.RESET_ALL}")
            return 0
        
        print(f"{Fore.CYAN}开始批量加载 {len(dir_paths)} 个目录{Style.RESET_ALL}")
        
        for i, dir_path in enumerate(dir_paths, 1):
            dir_path = dir_path.strip()
            if not dir_path:
                continue
                
            print(f"\n{Fore.YELLOW}[{i}/{len(dir_paths)}] 处理目录: {dir_path}{Style.RESET_ALL}")
            loaded_count = self.load_directory_context(dir_path, extensions)
            total_loaded += loaded_count
        
        print(f"\n{Fore.GREEN}批量目录加载完成！")
        print(f"总共处理了 {len(dir_paths)} 个目录")
        print(f"成功加载了 {total_loaded} 个文件{Style.RESET_ALL}")
        
        return total_loaded
    
    def get_context_info(self) -> str:
        """获取当前上下文信息"""
        if not self.file_context:
            return "当前没有加载任何文件上下文。"
        
        info = f"当前已加载 {len(self.file_context)} 个文件:\n"
        for file_path in self.file_context.keys():
            info += f"- {file_path}\n"
        return info
    
    def chat(self, message: str) -> str:
        """
        发送消息并获取AI回复
        
        Args:
            message: 用户消息
            
        Returns:
            AI回复
        """
        # 构建消息列表
        messages = [{"role": "system", "content": self.system_prompt}]
        
        # 添加文件上下文（如果有）
        if self.file_context:
            context_message = "以下是当前项目的文件内容:\n\n"
            for file_path, content in self.file_context.items():
                context_message += f"=== {file_path} ===\n{content}\n\n"
            messages.append({"role": "system", "content": context_message})
        
        # 添加历史对话
        messages.extend(self.conversation_history)
        
        # 添加当前消息
        messages.append({"role": "user", "content": message})
        
        try:
            # 调用OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=2000,
                timeout=120.0  # 为慢速模型如GLM-4.5设置120秒超时
            )
            
            ai_response = response.choices[0].message.content
            
            # 保存到对话历史
            self.conversation_history.append({"role": "user", "content": message})
            self.conversation_history.append({"role": "assistant", "content": ai_response})
            
            # 限制历史长度（保留最近10轮对话）
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
            
            return ai_response
            
        except Exception as e:
            return f"API调用出错: {e}"
    
    def clear_history(self):
        """清除对话历史"""
        self.conversation_history.clear()
        print(f"{Fore.GREEN}对话历史已清除{Style.RESET_ALL}")
    
    def clear_context(self):
        """清除文件上下文"""
        self.file_context.clear()
        print(f"{Fore.GREEN}文件上下文已清除{Style.RESET_ALL}")
    
    def save_conversation(self, file_path: str):
        """保存对话到文件"""
        try:
            conversation_data = {
                "timestamp": datetime.now().isoformat(),
                "model": self.model,
                "conversation": self.conversation_history,
                "file_context": list(self.file_context.keys())
            }
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(conversation_data, f, ensure_ascii=False, indent=2)
            
            print(f"{Fore.GREEN}对话已保存到: {file_path}{Style.RESET_ALL}")
            
        except Exception as e:
            print(f"{Fore.RED}保存对话时出错: {e}{Style.RESET_ALL}")


def interactive_mode(simulator: CursorChatSimulator):
    """交互模式"""
    print(f"{Fore.CYAN}=== Cursor Chat模拟器 ==={Style.RESET_ALL}")
    print(f"{Fore.GREEN}📁 当前工作目录: {simulator.work_dir}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}💡 可以直接使用文件名加载当前目录的文件{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}输入 '/help' 查看可用命令{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}输入 '/quit' 退出程序{Style.RESET_ALL}")
    print()
    
    while True:
        try:
            # 获取用户输入
            user_input = input(f"{Fore.GREEN}You: {Style.RESET_ALL}").strip()
            
            if not user_input:
                continue
            
            # 处理命令
            if user_input.startswith('/'):
                command_parts = user_input[1:].split()
                command = command_parts[0].lower()
                
                if command == 'help':
                    print(f"""
{Fore.CYAN}可用命令:{Style.RESET_ALL}
/help          - 显示此帮助信息
/quit          - 退出程序
/load <file1> [file2] [file3] ... - 加载单个或多个文件到上下文（支持相对路径）
/loaddir <dir> - 加载目录中的代码文件
/context       - 显示当前上下文信息
/clear         - 清除对话历史
/clearctx      - 清除文件上下文
/save <file>   - 保存对话到文件
/model <name>  - 切换模型
""")
                
                elif command == 'quit':
                    print(f"{Fore.YELLOW}再见！{Style.RESET_ALL}")
                    break
                
                elif command == 'load':
                    if len(command_parts) > 1:
                        # 检查是否有多个文件路径（通过空格分隔或引号包围）
                        remaining_input = ' '.join(command_parts[1:])
                        
                        # 简单解析：支持空格分隔或引号包围的文件路径
                        file_paths = []
                        if '"' in remaining_input or "'" in remaining_input:
                            # 处理带引号的文件路径
                            import shlex
                            try:
                                file_paths = shlex.split(remaining_input)
                            except ValueError:
                                # 如果解析失败，当作单个文件路径处理
                                file_paths = [remaining_input]
                        else:
                            # 简单的空格分隔
                            file_paths = remaining_input.split()
                        
                        # 检查是否包含通配符
                        has_wildcards = any('*' in path or '?' in path or '[' in path for path in file_paths)
                        
                        # 如果只有一个文件且不包含通配符，使用原始单文件加载逻辑
                        if len(file_paths) == 1 and not has_wildcards:
                            simulator.load_file_context(file_paths[0])
                        else:
                            # 多个文件或包含通配符，使用批量加载方法
                            simulator.load_multiple_files(file_paths)
                    else:
                        print(f"{Fore.RED}用法: /load <文件路径1> [文件路径2] [文件路径3] ...{Style.RESET_ALL}")
                        print(f"{Fore.YELLOW}示例（支持相对路径）:{Style.RESET_ALL}")
                        print(f"  /load main.py                    # 加载当前目录的文件")
                        print(f"  /load file1.py file2.py         # 加载多个文件")
                        print(f'  /load "file with spaces.py"     # 带空格的文件名')
                        print(f"  /load *.py                      # 当前目录所有Python文件")
                        print(f"  /load src/*.py tests/*.py       # 子目录的文件")
                        print(f"  /load **/*.py                   # 递归匹配所有Python文件")
                        print(f"  /load /abs/path/file.py         # 绝对路径也支持")
                
                elif command == 'loaddir':
                    if len(command_parts) > 1:
                        dir_path = ' '.join(command_parts[1:])
                        simulator.load_directory_context(dir_path)
                    else:
                        print(f"{Fore.RED}用法: /loaddir <目录路径>{Style.RESET_ALL}")
                
                elif command == 'context':
                    print(simulator.get_context_info())
                
                elif command == 'clear':
                    simulator.clear_history()
                
                elif command == 'clearctx':
                    simulator.clear_context()
                
                elif command == 'save':
                    if len(command_parts) > 1:
                        file_path = ' '.join(command_parts[1:])
                        simulator.save_conversation(file_path)
                    else:
                        print(f"{Fore.RED}用法: /save <文件路径>{Style.RESET_ALL}")
                
                elif command == 'model':
                    if len(command_parts) > 1:
                        new_model = command_parts[1]
                        simulator.model = new_model
                        print(f"{Fore.GREEN}模型已切换到: {new_model}{Style.RESET_ALL}")
                    else:
                        print(f"{Fore.YELLOW}当前模型: {simulator.model}{Style.RESET_ALL}")
                
                else:
                    print(f"{Fore.RED}未知命令: {command}{Style.RESET_ALL}")
                
                continue
            
            # 发送消息给AI
            print(f"{Fore.BLUE}AI: {Style.RESET_ALL}", end="")
            response = simulator.chat(user_input)
            print(response)
            print()
            
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}程序被中断{Style.RESET_ALL}")
            break
        except EOFError:
            print(f"\n{Fore.YELLOW}再见！{Style.RESET_ALL}")
            break


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="Cursor Chat功能模拟器")
    parser.add_argument("--api-key", help="OpenAI API密钥")
    parser.add_argument("--model", default="glm-4.5", help="使用的模型")
    parser.add_argument("--base-url", help="API基础URL")
    parser.add_argument("--work-dir", help="工作目录（用于相对路径解析）")
    parser.add_argument("--message", "-m", help="直接发送消息（非交互模式）")
    parser.add_argument("--load-files", nargs='*', help="加载一个或多个文件到上下文（支持通配符）")
    parser.add_argument("--load-dirs", nargs='*', help="加载一个或多个目录到上下文")
    parser.add_argument("--config", help="配置文件路径")
    
    args = parser.parse_args()
    
    # 加载配置文件（如果存在）
    config = {}
    if args.config and os.path.exists(args.config):
        try:
            with open(args.config, 'r', encoding='utf-8') as f:
                config = json.load(f)
        except Exception as e:
            print(f"加载配置文件失败: {e}")
    
    # 参数优先级：命令行参数 > 配置文件 > 环境变量 > 默认值
    api_key = args.api_key or config.get("api_key") or os.getenv("GLM_API_KEY") or os.getenv("DEEPSEEK_API_KEY") or os.getenv("OPENAI_API_KEY")
    model = args.model or config.get("model", "glm-4.5")
    base_url = args.base_url or config.get("base_url")
    work_dir = args.work_dir or config.get("work_dir")
    
    try:
        # 创建模拟器实例
        simulator = CursorChatSimulator(api_key=api_key, model=model, base_url=base_url, work_dir=work_dir)
        
        # 加载文件或目录
        if args.load_files:
            if len(args.load_files) == 1 and not any('*' in path or '?' in path or '[' in path for path in args.load_files):
                # 单个文件且无通配符，使用原始方法
                simulator.load_file_context(args.load_files[0])
            else:
                # 多个文件或包含通配符，使用批量加载方法
                simulator.load_multiple_files(args.load_files)
        
        if args.load_dirs:
            if len(args.load_dirs) == 1:
                # 单个目录，使用原始方法
                simulator.load_directory_context(args.load_dirs[0])
            else:
                # 多个目录，使用批量加载方法
                simulator.load_multiple_directories(args.load_dirs)
        
        # 如果指定了消息，直接处理并退出
        if args.message:
            response = simulator.chat(args.message)
            print(response)
            return
        
        # 启动交互模式
        interactive_mode(simulator)
        
    except ValueError as e:
        print(f"{Fore.RED}配置错误: {e}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}请设置DEEPSEEK_API_KEY或OPENAI_API_KEY环境变量或使用--api-key参数{Style.RESET_ALL}")
        sys.exit(1)
    except Exception as e:
        print(f"{Fore.RED}程序运行出错: {e}{Style.RESET_ALL}")
        sys.exit(1)


if __name__ == "__main__":
    main()
