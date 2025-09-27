#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试DeepSeek API连接
"""

import os
import sys
from pathlib import Path

# 将当前目录添加到Python路径中
sys.path.insert(0, str(Path(__file__).parent))

try:
    from cursor_chat_simulator import CursorChatSimulator
except ImportError as e:
    print(f"导入错误: {e}")
    sys.exit(1)

def test_connection():
    """测试API连接"""
    print("🔌 测试DeepSeek API连接...")
    print("=" * 40)
    
    try:
        # 使用提供的API配置
        api_key = "def8dc271beb4a6989ffbfe322caefb0"
        model = "DeepSeek-V3"
        base_url = "https://maas-apigateway.dt.zte.com.cn/model/deepseek-671b/v1/"
        
        print(f"API密钥: {api_key[:8]}...")
        print(f"模型: {model}")
        print(f"基础URL: {base_url}")
        print()
        
        # 创建模拟器实例
        simulator = CursorChatSimulator(
            api_key=api_key,
            model=model,
            base_url=base_url
        )
        
        print("✅ 模拟器初始化成功")
        
        # 发送测试消息
        print("📤 发送测试消息...")
        test_message = "你好，请简短回复确认连接正常"
        
        response = simulator.chat(test_message)
        
        if "API调用出错" in response:
            print("❌ API调用失败:")
            print(response)
            return False
        else:
            print("✅ API调用成功!")
            print(f"📤 发送: {test_message}")
            print(f"📥 回复: {response}")
            return True
            
    except Exception as e:
        print(f"❌ 连接测试失败: {e}")
        return False

def main():
    """主函数"""
    success = test_connection()
    
    if success:
        print("\n🎉 连接测试通过！您可以正常使用Cursor Chat模拟器了。")
        print("\n启动命令:")
        print("  python3 cursor_chat_simulator.py")
        print("  或")
        print("  ./quick_start.py")
    else:
        print("\n❌ 连接测试失败，请检查：")
        print("1. 网络连接是否正常")
        print("2. API密钥是否正确")
        print("3. API端点URL是否可访问")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
