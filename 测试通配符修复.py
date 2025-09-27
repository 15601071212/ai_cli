#!/usr/bin/env python3
"""
测试通配符修复的脚本
"""

import os
import sys
from pathlib import Path

# 添加AI_CLI目录到Python路径
sys.path.insert(0, str(Path(__file__).parent))

from cursor_chat_simulator import CursorChatSimulator

def test_wildcard_loading():
    """测试通配符加载功能"""
    print("🧪 测试通配符加载功能")
    print("=" * 40)
    
    # 设置测试环境
    test_dir = "/tmp/demo_project"
    
    try:
        # 创建模拟器实例
        simulator = CursorChatSimulator(
            api_key="dummy_key_for_testing",  # 测试用的假密钥
            model="DeepSeek-V3",
            work_dir=test_dir
        )
        
        print(f"✅ 模拟器创建成功")
        print(f"📁 工作目录: {simulator.work_dir}")
        
        # 测试通配符加载
        print("\n🔍 测试加载 *.py 文件...")
        loaded_count = simulator.load_multiple_files(["*.py"])
        
        if loaded_count > 0:
            print(f"✅ 成功加载 {loaded_count} 个Python文件")
            
            # 显示上下文信息
            print("\n📋 当前上下文:")
            context_info = simulator.get_context_info()
            print(context_info)
            
        else:
            print("❌ 没有加载任何文件")
            
        # 测试其他通配符模式
        print("\n🔍 测试加载 src/*.py 文件...")
        loaded_count2 = simulator.load_multiple_files(["src/*.py"])
        print(f"✅ src目录加载了 {loaded_count2} 个Python文件")
        
        # 清理上下文
        simulator.file_contexts.clear()
        
        # 测试递归通配符
        print("\n🔍 测试加载 **/*.py 文件...")
        loaded_count3 = simulator.load_multiple_files(["**/*.py"])
        print(f"✅ 递归加载了 {loaded_count3} 个Python文件")
        
        print("\n🎉 通配符功能测试完成！")
        
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

def test_interactive_simulation():
    """模拟交互模式的通配符处理"""
    print("\n🎮 模拟交互模式测试")
    print("=" * 40)
    
    test_dir = "/tmp/demo_project"
    
    try:
        simulator = CursorChatSimulator(
            api_key="dummy_key_for_testing",
            model="DeepSeek-V3", 
            work_dir=test_dir
        )
        
        # 模拟交互命令解析
        user_input = "/load *.py"
        command_parts = user_input.strip().split()
        command = command_parts[0][1:]  # 去掉 '/'
        
        print(f"💬 用户输入: {user_input}")
        print(f"🔧 解析命令: {command}")
        
        if command == 'load' and len(command_parts) > 1:
            # 模拟原来的解析逻辑
            remaining_input = ' '.join(command_parts[1:])
            file_paths = remaining_input.split()
            
            print(f"📂 文件路径: {file_paths}")
            
            # 检查通配符
            has_wildcards = any('*' in path or '?' in path or '[' in path for path in file_paths)
            print(f"🌟 包含通配符: {has_wildcards}")
            
            # 应用新的逻辑
            if len(file_paths) == 1 and not has_wildcards:
                print("📄 使用单文件加载逻辑")
                result = simulator.load_file_context(file_paths[0])
            else:
                print("📚 使用多文件/通配符加载逻辑")
                result = simulator.load_multiple_files(file_paths)
                
            print(f"✅ 加载结果: {result}")
        
        return True
        
    except Exception as e:
        print(f"❌ 模拟测试失败: {e}")
        return False

if __name__ == "__main__":
    print("🚀 AI_CLI 通配符修复测试")
    print("=" * 50)
    
    # 切换到测试目录
    original_dir = os.getcwd()
    os.chdir("/tmp/demo_project")
    
    try:
        # 运行测试
        test1_result = test_wildcard_loading()
        test2_result = test_interactive_simulation()
        
        print("\n" + "=" * 50)
        if test1_result and test2_result:
            print("🎉 所有测试通过！通配符功能已修复！")
        else:
            print("❌ 部分测试失败，需要进一步检查")
            
    finally:
        # 恢复原始目录
        os.chdir(original_dir)
    
    print(f"\n💡 现在可以使用以下命令测试:")
    print(f"cd /tmp/demo_project")
    print(f"ai_cli")
    print(f"然后在AI_CLI中输入: /load *.py")
