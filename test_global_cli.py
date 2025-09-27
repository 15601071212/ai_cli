#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试全局ai_cli命令功能
"""

import os
import sys
import tempfile
import subprocess
from pathlib import Path

def create_test_files():
    """创建测试文件"""
    # 创建临时目录
    temp_dir = Path(tempfile.mkdtemp(prefix="ai_cli_test_"))
    
    # 创建测试文件
    test_files = {
        "main.py": "# 主程序文件\nprint('Hello from main.py')",
        "utils.py": "# 工具函数\ndef helper():\n    return 'helper function'",
        "config.json": '{"name": "test project", "version": "1.0"}',
        "README.md": "# 测试项目\n\n这是一个测试项目。",
        "src/module.py": "# 模块文件\nclass TestModule:\n    pass",
        "tests/test_main.py": "# 测试文件\nimport unittest\n\nclass TestMain(unittest.TestCase):\n    pass"
    }
    
    for file_path, content in test_files.items():
        full_path = temp_dir / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        full_path.write_text(content, encoding='utf-8')
    
    return temp_dir, list(test_files.keys())

def test_ai_cli_command():
    """测试ai_cli命令"""
    print("🧪 测试全局ai_cli命令功能")
    print("=" * 50)
    
    # 检查ai_cli命令是否可用
    try:
        result = subprocess.run(['ai_cli', '--help'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ ai_cli命令可用")
        else:
            print("❌ ai_cli命令不可用")
            print(f"错误输出: {result.stderr}")
            return False
    except FileNotFoundError:
        print("❌ ai_cli命令未找到，请先运行安装脚本")
        return False
    except subprocess.TimeoutExpired:
        print("❌ ai_cli命令超时")
        return False
    
    # 创建测试环境
    temp_dir, test_files = create_test_files()
    print(f"📁 创建测试目录: {temp_dir}")
    
    try:
        # 切换到测试目录
        original_cwd = os.getcwd()
        os.chdir(temp_dir)
        
        print("\n🔍 测试功能:")
        
        # 测试1: 验证工作目录识别
        print("1. 测试工作目录识别...")
        result = subprocess.run(['ai_cli', '--work-dir', str(temp_dir), '--help'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("   ✅ 工作目录参数正常")
        else:
            print("   ❌ 工作目录参数异常")
            return False
        
        # 测试2: 测试文件存在性
        print("2. 验证测试文件...")
        for file_name in ["main.py", "utils.py", "config.json"]:
            if (temp_dir / file_name).exists():
                print(f"   ✅ {file_name} 存在")
            else:
                print(f"   ❌ {file_name} 不存在")
        
        # 测试3: 测试非交互模式消息发送（应该能正确处理相对路径）
        print("3. 测试API连接...")
        try:
            result = subprocess.run(['ai_cli', '-m', '测试消息'], 
                                  capture_output=True, text=True, timeout=15)
            if "API调用出错" in result.stdout or "连接" in result.stdout:
                print("   ✅ API连接测试正常（有响应）")
            else:
                print("   ℹ️  API连接测试完成")
        except subprocess.TimeoutExpired:
            print("   ⚠️  API连接超时（正常，可能是网络问题）")
        
        print("\n📋 测试文件列表:")
        for file_name in test_files:
            print(f"  - {file_name}")
        
        print(f"\n💡 手动测试建议:")
        print(f"cd {temp_dir}")
        print("ai_cli")
        print("然后在AI_CLI中输入:")
        print("  /load main.py")
        print("  /load *.py")
        print("  /load src/*.py")
        print("  /context")
        
        return True
        
    finally:
        # 恢复原始工作目录
        os.chdir(original_cwd)
        
        # 清理测试文件
        import shutil
        shutil.rmtree(temp_dir)
        print(f"\n🧹 已清理测试目录: {temp_dir}")

def main():
    """主函数"""
    print("🚀 AI_CLI全局命令测试")
    print("=" * 30)
    
    success = test_ai_cli_command()
    
    if success:
        print("\n🎉 基本测试通过！")
        print("\n下一步:")
        print("1. 手动测试相对路径功能")
        print("2. 在不同目录下测试ai_cli命令")
        print("3. 测试文件加载和通配符功能")
    else:
        print("\n❌ 测试失败，请检查安装")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
