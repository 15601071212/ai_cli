#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试多文件加载功能
"""

import os
import tempfile
from pathlib import Path

def create_test_files():
    """创建测试文件"""
    # 创建临时目录
    temp_dir = Path(tempfile.mkdtemp(prefix="cursor_test_"))
    
    # 创建几个测试文件
    test_files = {
        "file1.py": "# 这是测试文件1\nprint('Hello from file1')",
        "file2.py": "# 这是测试文件2\nprint('Hello from file2')",
        "file3.txt": "这是一个文本文件\n包含一些内容",
        "subdir/file4.py": "# 这是子目录中的文件\nprint('Hello from subdir')",
        "config.json": '{"name": "test", "value": 123}'
    }
    
    for file_path, content in test_files.items():
        full_path = temp_dir / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        full_path.write_text(content, encoding='utf-8')
    
    return temp_dir, list(test_files.keys())

def test_load_commands():
    """测试各种 /load 命令"""
    from cursor_chat_simulator import CursorChatSimulator
    
    # 创建测试文件
    temp_dir, test_files = create_test_files()
    print(f"创建测试目录: {temp_dir}")
    
    try:
        # 创建模拟器实例（使用测试配置）
        simulator = CursorChatSimulator(
            api_key="test_key",
            model="DeepSeek-V3",
            base_url="https://maas-apigateway.dt.zte.com.cn/model/deepseek-671b/v1/"
        )
        
        print("\n=== 测试1: 加载单个文件 ===")
        file1_path = str(temp_dir / "file1.py")
        result = simulator.load_file_context(file1_path)
        print(f"加载结果: {result}")
        
        print("\n=== 测试2: 加载多个指定文件 ===")
        files_to_load = [
            str(temp_dir / "file1.py"),
            str(temp_dir / "file2.py"),
            str(temp_dir / "config.json")
        ]
        result = simulator.load_multiple_files(files_to_load)
        print(f"加载的文件数量: {result}")
        
        print("\n=== 测试3: 使用通配符加载文件 ===")
        pattern_files = [
            str(temp_dir / "*.py"),
            str(temp_dir / "*.json")
        ]
        result = simulator.load_multiple_files(pattern_files)
        print(f"通配符匹配加载的文件数量: {result}")
        
        print("\n=== 测试4: 递归通配符 ===")
        recursive_pattern = [str(temp_dir / "**/*.py")]
        result = simulator.load_multiple_files(recursive_pattern)
        print(f"递归匹配加载的文件数量: {result}")
        
        print("\n=== 测试5: 查看加载的文件上下文 ===")
        context_info = simulator.get_context_info()
        print(context_info)
        
        print("\n✅ 所有测试完成！")
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
    finally:
        # 清理测试文件
        import shutil
        shutil.rmtree(temp_dir)
        print(f"\n🧹 已清理测试目录: {temp_dir}")

def show_usage_examples():
    """显示使用示例"""
    print("📖 /load 命令使用示例:")
    print("=" * 50)
    print()
    print("1. 加载单个文件:")
    print("   /load main.py")
    print()
    print("2. 加载多个指定文件:")
    print("   /load main.py utils.py config.py")
    print()
    print("3. 加载带空格的文件名:")
    print('   /load "my file.py" "another file.txt"')
    print()
    print("4. 使用通配符加载同类文件:")
    print("   /load *.py")
    print("   /load *.json")
    print("   /load src/*.py")
    print()
    print("5. 加载多个目录的文件:")
    print("   /load src/*.py tests/*.py")
    print()
    print("6. 递归加载所有匹配文件:")
    print("   /load **/*.py")
    print("   /load **/test_*.py")
    print()
    print("💡 提示:")
    print("- 支持所有常见的通配符: *, ?, [abc], **")
    print("- 重复的文件只会加载一次")
    print("- 非文本文件会自动跳过")
    print("- 使用 /context 查看当前已加载的文件")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        test_load_commands()
    else:
        show_usage_examples()
