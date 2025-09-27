#!/bin/bash
# Cursor Chat模拟器安装脚本

set -e

echo "=== Cursor Chat模拟器安装脚本 ==="

# 检查Python版本
echo "检查Python版本..."
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "Python版本: $python_version"

if [[ $(echo "$python_version >= 3.7" | bc -l) -eq 0 ]]; then
    echo "错误: 需要Python 3.7或更高版本"
    exit 1
fi

# 检查pip
echo "检查pip..."
if ! command -v pip3 &> /dev/null; then
    echo "错误: 未找到pip3，请先安装pip"
    exit 1
fi

# 安装依赖
echo "安装Python依赖包..."
pip3 install -q openai colorama

# 可选：安装其他有用的包
read -p "是否安装可选依赖包（pandas, numpy, requests）？ [y/N] " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "安装可选依赖包..."
    pip3 install -q pandas numpy requests
fi

# 设置权限
echo "设置执行权限..."
chmod +x cursor_chat_simulator.py
chmod +x cursor_chat_example.py

# 创建配置文件
if [ ! -f "cursor_chat_config.json" ]; then
    echo "创建默认配置文件..."
    cp cursor_chat_config.json cursor_chat_config_example.json
fi

# 创建对话存储目录
mkdir -p conversations

echo ""
echo "=== 安装完成 ==="
echo ""
echo "使用方法："
echo "1. 设置API密钥："
echo "   export OPENAI_API_KEY='your-api-key-here'"
echo ""
echo "2. 启动交互模式："
echo "   python3 cursor_chat_simulator.py"
echo ""
echo "3. 查看使用说明："
echo "   cat cursor_chat_使用说明.md"
echo ""
echo "4. 运行示例："
echo "   python3 cursor_chat_example.py"
echo ""

# 检查API密钥
if [ -z "$OPENAI_API_KEY" ]; then
    echo "注意: 请设置OPENAI_API_KEY环境变量"
    echo "或在配置文件中设置api_key"
else
    echo "检测到OPENAI_API_KEY已设置"
    echo ""
    echo "测试连接..."
    python3 -c "
from cursor_chat_simulator import CursorChatSimulator
try:
    ai = CursorChatSimulator()
    response = ai.chat('Hello')
    print('✓ API连接测试成功')
except Exception as e:
    print(f'✗ API连接测试失败: {e}')
"
fi

echo ""
echo "安装完成！享受AI编程助手吧！"
