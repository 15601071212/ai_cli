#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cursor Chat模拟器快速启动脚本
"""

import os
import sys
from pathlib import Path

def main():
    """快速启动程序"""
    print("🚀 Cursor Chat模拟器快速启动")
    print("=" * 40)
    
    # 检查API密钥
    api_key = os.getenv("DEEPSEEK_API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ 未检测到DEEPSEEK_API_KEY或OPENAI_API_KEY环境变量")
        print("\n请设置API密钥:")
        print("export DEEPSEEK_API_KEY='def8dc271beb4a6989ffbfe322caefb0'")
        print("或")
        print("export OPENAI_API_KEY='your-api-key-here'")
        print("\n或者使用配置文件:")
        print("编辑 cursor_chat_config.json 文件")
        return 1
    
    print("✅ 检测到API密钥已设置")
    
    # 检查依赖
    try:
        import openai
        print("✅ OpenAI库已安装")
    except ImportError:
        print("❌ OpenAI库未安装")
        print("请运行: pip install openai")
        return 1
    
    try:
        import colorama
        print("✅ Colorama库已安装")
    except ImportError:
        print("⚠️  Colorama库未安装（可选），建议安装: pip install colorama")
    
    print("\n🎯 选择启动模式:")
    print("1. 交互模式")
    print("2. 运行示例")
    print("3. 查看帮助")
    
    choice = input("\n请选择 (1-3): ").strip()
    
    if choice == "1":
        print("\n启动交互模式...")
        os.system("python3 cursor_chat_simulator.py")
    elif choice == "2":
        print("\n运行示例...")
        os.system("python3 cursor_chat_example.py")
    elif choice == "3":
        print("\n查看帮助...")
        os.system("python3 cursor_chat_simulator.py --help")
    else:
        print("无效选择")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
