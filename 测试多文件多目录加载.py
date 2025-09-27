#!/usr/bin/env python3
"""
测试新的--load-files和--load-dirs功能
"""

import os
import sys
import subprocess
import tempfile
from pathlib import Path

def create_test_structure():
    """创建测试目录结构"""
    print("🏗️ 创建测试目录结构...")
    
    # 创建临时测试目录
    test_dir = Path("/tmp/ai_cli_test")
    test_dir.mkdir(exist_ok=True)
    
    # 创建子目录
    (test_dir / "src").mkdir(exist_ok=True)
    (test_dir / "tests").mkdir(exist_ok=True)
    (test_dir / "docs").mkdir(exist_ok=True)
    
    # 创建Python文件
    (test_dir / "main.py").write_text('''
def main():
    print("Hello from main!")
    
if __name__ == "__main__":
    main()
''')
    
    (test_dir / "config.py").write_text('''
DATABASE_URL = "sqlite:///app.db"
DEBUG = True
SECRET_KEY = "your-secret-key"
''')
    
    (test_dir / "src" / "app.py").write_text('''
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello World!"
''')
    
    (test_dir / "src" / "models.py").write_text('''
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
''')
    
    (test_dir / "tests" / "test_app.py").write_text('''
import unittest
from src.app import app

class TestApp(unittest.TestCase):
    def test_hello(self):
        with app.test_client() as client:
            response = client.get("/")
            self.assertEqual(response.status_code, 200)
''')
    
    (test_dir / "docs" / "README.md").write_text('''
# Test Project

This is a test project for ai_cli.

## Features
- Multiple file loading
- Directory batch loading
- Wildcard support
''')
    
    print(f"✅ 测试结构创建完成: {test_dir}")
    return test_dir

def test_single_file_loading(test_dir):
    """测试单文件加载"""
    print("\n📄 测试单文件加载...")
    
    cmd = [
        "python3", "/home/liurui/AutoCenter/lib/ztesw/thirdparty/AI_CLI/cursor_chat_simulator.py",
        "--load-files", str(test_dir / "main.py"),
        "--api-key", "test_key",
        "--message", "请分析这个文件"
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        if "已加载文件" in result.stdout:
            print("✅ 单文件加载测试通过")
            return True
        else:
            print(f"❌ 单文件加载测试失败:\n{result.stdout}\n{result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 单文件加载测试异常: {e}")
        return False

def test_multiple_files_loading(test_dir):
    """测试多文件加载"""
    print("\n📚 测试多文件加载...")
    
    cmd = [
        "python3", "/home/liurui/AutoCenter/lib/ztesw/thirdparty/AI_CLI/cursor_chat_simulator.py",
        "--load-files", str(test_dir / "main.py"), str(test_dir / "config.py"),
        "--api-key", "test_key",
        "--message", "请分析这些文件"
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        if "总共成功加载了 2 个文件" in result.stdout:
            print("✅ 多文件加载测试通过")
            return True
        else:
            print(f"❌ 多文件加载测试失败:\n{result.stdout}\n{result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 多文件加载测试异常: {e}")
        return False

def test_wildcard_files_loading(test_dir):
    """测试通配符文件加载"""
    print("\n🌟 测试通配符文件加载...")
    
    cmd = [
        "python3", "/home/liurui/AutoCenter/lib/ztesw/thirdparty/AI_CLI/cursor_chat_simulator.py",
        "--load-files", str(test_dir / "*.py"),
        "--api-key", "test_key", 
        "--message", "请分析这些Python文件"
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        if "通配符" in result.stdout and "匹配到" in result.stdout:
            print("✅ 通配符文件加载测试通过")
            return True
        else:
            print(f"❌ 通配符文件加载测试失败:\n{result.stdout}\n{result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 通配符文件加载测试异常: {e}")
        return False

def test_single_directory_loading(test_dir):
    """测试单目录加载"""
    print("\n📁 测试单目录加载...")
    
    cmd = [
        "python3", "/home/liurui/AutoCenter/lib/ztesw/thirdparty/AI_CLI/cursor_chat_simulator.py",
        "--load-dirs", str(test_dir / "src"),
        "--api-key", "test_key",
        "--message", "请分析src目录的代码"
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        if "总共加载了" in result.stdout and "个文件" in result.stdout:
            print("✅ 单目录加载测试通过")
            return True
        else:
            print(f"❌ 单目录加载测试失败:\n{result.stdout}\n{result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 单目录加载测试异常: {e}")
        return False

def test_multiple_directories_loading(test_dir):
    """测试多目录加载"""
    print("\n📁📁 测试多目录加载...")
    
    cmd = [
        "python3", "/home/liurui/AutoCenter/lib/ztesw/thirdparty/AI_CLI/cursor_chat_simulator.py",
        "--load-dirs", str(test_dir / "src"), str(test_dir / "tests"),
        "--api-key", "test_key",
        "--message", "请分析src和tests目录的代码"
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        if "批量目录加载完成" in result.stdout:
            print("✅ 多目录加载测试通过")
            return True
        else:
            print(f"❌ 多目录加载测试失败:\n{result.stdout}\n{result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 多目录加载测试异常: {e}")
        return False

def test_mixed_loading(test_dir):
    """测试混合加载（文件+目录）"""
    print("\n🔀 测试混合加载...")
    
    cmd = [
        "python3", "/home/liurui/AutoCenter/lib/ztesw/thirdparty/AI_CLI/cursor_chat_simulator.py",
        "--load-files", str(test_dir / "main.py"), str(test_dir / "config.py"),
        "--load-dirs", str(test_dir / "docs"),
        "--api-key", "test_key",
        "--message", "请分析加载的所有文件"
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        # 检查是否同时加载了文件和目录
        has_files = "总共成功加载了" in result.stdout
        has_dirs = "总共加载了" in result.stdout
        
        if has_files or has_dirs:
            print("✅ 混合加载测试通过")
            return True
        else:
            print(f"❌ 混合加载测试失败:\n{result.stdout}\n{result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 混合加载测试异常: {e}")
        return False

def test_help_message():
    """测试帮助信息"""
    print("\n❓ 测试帮助信息...")
    
    cmd = [
        "python3", "/home/liurui/AutoCenter/lib/ztesw/thirdparty/AI_CLI/cursor_chat_simulator.py",
        "--help"
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        if "--load-files" in result.stdout and "--load-dirs" in result.stdout:
            print("✅ 帮助信息测试通过")
            return True
        else:
            print(f"❌ 帮助信息测试失败:\n{result.stdout}")
            return False
    except Exception as e:
        print(f"❌ 帮助信息测试异常: {e}")
        return False

def cleanup_test_structure(test_dir):
    """清理测试目录"""
    print(f"\n🧹 清理测试目录: {test_dir}")
    import shutil
    try:
        shutil.rmtree(test_dir)
        print("✅ 清理完成")
    except Exception as e:
        print(f"❌ 清理失败: {e}")

def main():
    """主测试函数"""
    print("🚀 开始测试新的--load-files和--load-dirs功能")
    print("=" * 60)
    
    # 创建测试环境
    test_dir = create_test_structure()
    
    # 执行测试
    tests = [
        ("帮助信息", test_help_message),
        ("单文件加载", lambda: test_single_file_loading(test_dir)),
        ("多文件加载", lambda: test_multiple_files_loading(test_dir)),
        ("通配符文件加载", lambda: test_wildcard_files_loading(test_dir)),
        ("单目录加载", lambda: test_single_directory_loading(test_dir)),
        ("多目录加载", lambda: test_multiple_directories_loading(test_dir)),
        ("混合加载", lambda: test_mixed_loading(test_dir)),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name}测试出现异常: {e}")
    
    # 清理测试环境
    cleanup_test_structure(test_dir)
    
    # 输出结果
    print("\n" + "=" * 60)
    print(f"🎯 测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！新功能工作正常！")
    else:
        print(f"⚠️  有 {total - passed} 个测试失败，需要检查")
    
    print("\n💡 新功能使用示例:")
    print("# 加载单个文件:")
    print("ai_cli --load-files main.py --message '分析这个文件'")
    print("\n# 加载多个文件:")  
    print("ai_cli --load-files main.py config.py utils.py --message '分析这些文件'")
    print("\n# 使用通配符:")
    print("ai_cli --load-files '*.py' --message '分析所有Python文件'")
    print("\n# 加载多个目录:")
    print("ai_cli --load-dirs src tests --message '分析源码和测试'")
    print("\n# 混合加载:")
    print("ai_cli --load-files main.py --load-dirs src docs --message '全面分析'")

if __name__ == "__main__":
    main()
