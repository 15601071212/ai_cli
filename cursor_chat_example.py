#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cursor Chat模拟器使用示例
演示如何在自动化脚本中集成AI代码助手功能
"""

import os
import sys
from pathlib import Path

# 添加当前目录到路径
sys.path.insert(0, str(Path(__file__).parent))

try:
    from cursor_chat_simulator import CursorChatSimulator
except ImportError:
    print("请确保 cursor_chat_simulator.py 在同一目录下")
    sys.exit(1)


def example_code_review():
    """示例：自动代码审查"""
    print("=== 代码审查示例 ===")
    
    # 创建AI助手实例
    ai = CursorChatSimulator()
    
    # 加载当前目录的Python文件
    current_dir = Path(__file__).parent
    python_files = list(current_dir.glob("*.py"))
    
    for py_file in python_files[:3]:  # 限制只审查前3个文件
        print(f"\n审查文件: {py_file.name}")
        ai.load_file_context(str(py_file))
        
        response = ai.chat(f"请审查文件 {py_file.name} 的代码质量，提供改进建议")
        print(f"AI建议：\n{response}\n")
        
        # 清除上下文，避免混淆
        ai.clear_context()


def example_code_generation():
    """示例：代码生成"""
    print("=== 代码生成示例 ===")
    
    ai = CursorChatSimulator()
    
    # 生成工具函数
    prompts = [
        "生成一个Python函数，用于读取CSV文件并返回pandas DataFrame",
        "生成一个装饰器，用于记录函数执行时间",
        "生成一个类，用于管理配置文件的读取和写入"
    ]
    
    for prompt in prompts:
        print(f"\n请求: {prompt}")
        response = ai.chat(prompt)
        print(f"生成的代码：\n{response}\n")


def example_bug_detection():
    """示例：Bug检测"""
    print("=== Bug检测示例 ===")
    
    ai = CursorChatSimulator()
    
    # 一段有问题的代码
    buggy_code = '''
def divide_numbers(a, b):
    result = a / b
    return result

def process_list(items):
    total = 0
    for i in range(len(items) + 1):
        total += items[i]
    return total

def read_file(filename):
    file = open(filename, 'r')
    content = file.read()
    return content
'''
    
    # 将代码写入临时文件
    temp_file = Path(__file__).parent / "temp_buggy_code.py"
    with open(temp_file, 'w', encoding='utf-8') as f:
        f.write(buggy_code)
    
    # 加载并分析
    ai.load_file_context(str(temp_file))
    response = ai.chat("请检查这段代码中的潜在问题和bug，并提供修复建议")
    print(f"Bug分析结果：\n{response}")
    
    # 清理临时文件
    temp_file.unlink()


def example_documentation_generation():
    """示例：文档生成"""
    print("=== 文档生成示例 ===")
    
    ai = CursorChatSimulator()
    
    # 加载主模块文件
    main_file = Path(__file__).parent / "cursor_chat_simulator.py"
    if main_file.exists():
        ai.load_file_context(str(main_file))
        
        response = ai.chat("请为CursorChatSimulator类生成详细的API文档，包括所有方法的说明")
        print(f"生成的文档：\n{response}")


def example_test_generation():
    """示例：测试代码生成"""
    print("=== 测试代码生成示例 ===")
    
    ai = CursorChatSimulator()
    
    # 示例函数
    sample_code = '''
def calculate_factorial(n):
    """计算n的阶乘"""
    if n < 0:
        raise ValueError("n必须是非负整数")
    if n == 0 or n == 1:
        return 1
    return n * calculate_factorial(n - 1)

def is_palindrome(text):
    """检查字符串是否为回文"""
    text = text.lower().replace(' ', '')
    return text == text[::-1]
'''
    
    # 写入临时文件
    temp_file = Path(__file__).parent / "temp_sample_code.py"
    with open(temp_file, 'w', encoding='utf-8') as f:
        f.write(sample_code)
    
    ai.load_file_context(str(temp_file))
    response = ai.chat("请为这些函数生成完整的单元测试代码，使用pytest框架")
    print(f"生成的测试代码：\n{response}")
    
    # 清理临时文件
    temp_file.unlink()


def example_code_optimization():
    """示例：代码优化建议"""
    print("=== 代码优化示例 ===")
    
    ai = CursorChatSimulator()
    
    # 需要优化的代码
    slow_code = '''
def find_duplicates(numbers):
    duplicates = []
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j] and numbers[i] not in duplicates:
                duplicates.append(numbers[i])
    return duplicates

def process_data(data):
    result = []
    for item in data:
        temp = []
        for char in item:
            temp.append(char.upper())
        result.append(''.join(temp))
    return result
'''
    
    temp_file = Path(__file__).parent / "temp_slow_code.py"
    with open(temp_file, 'w', encoding='utf-8') as f:
        f.write(slow_code)
    
    ai.load_file_context(str(temp_file))
    response = ai.chat("请分析这段代码的性能问题，并提供优化后的版本")
    print(f"优化建议：\n{response}")
    
    # 清理临时文件
    temp_file.unlink()


def main():
    """主函数 - 运行所有示例"""
    print("Cursor Chat模拟器使用示例")
    print("=" * 50)
    
    # 检查API密钥
    if not os.getenv("OPENAI_API_KEY"):
        print("警告: 未设置OPENAI_API_KEY环境变量")
        print("请设置API密钥后再运行示例")
        return
    
    examples = [
        ("代码审查", example_code_review),
        ("代码生成", example_code_generation),
        ("Bug检测", example_bug_detection),
        ("文档生成", example_documentation_generation),
        ("测试生成", example_test_generation),
        ("代码优化", example_code_optimization)
    ]
    
    for name, func in examples:
        try:
            print(f"\n{'='*20} {name} {'='*20}")
            func()
        except Exception as e:
            print(f"示例 {name} 执行失败: {e}")
        
        # 询问是否继续
        if input("\n按Enter继续下一个示例，或输入'q'退出: ").strip().lower() == 'q':
            break
    
    print("\n所有示例完成！")


if __name__ == "__main__":
    main()
