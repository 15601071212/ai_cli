#!/bin/bash
# AI_CLI全局安装脚本

set -e  # 遇到错误时退出

echo "🚀 AI_CLI全局安装脚本"
echo "=" * 40

# 获取当前AI_CLI目录的绝对路径
AI_CLI_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "📁 AI_CLI目录: $AI_CLI_DIR"

# 检查必要文件是否存在
if [ ! -f "$AI_CLI_DIR/ai_cli" ]; then
    echo "❌ 错误：ai_cli脚本不存在"
    exit 1
fi

if [ ! -f "$AI_CLI_DIR/cursor_chat_simulator.py" ]; then
    echo "❌ 错误：cursor_chat_simulator.py不存在"
    exit 1
fi

# 检查用户bin目录
USER_BIN_DIR="$HOME/.local/bin"
if [ ! -d "$USER_BIN_DIR" ]; then
    echo "📁 创建用户bin目录: $USER_BIN_DIR"
    mkdir -p "$USER_BIN_DIR"
fi

# 创建符号链接
LINK_PATH="$USER_BIN_DIR/ai_cli"
if [ -L "$LINK_PATH" ] || [ -f "$LINK_PATH" ]; then
    echo "⚠️  ai_cli命令已存在，将覆盖"
    rm -f "$LINK_PATH"
fi

echo "🔗 创建符号链接: $LINK_PATH -> $AI_CLI_DIR/ai_cli"
ln -s "$AI_CLI_DIR/ai_cli" "$LINK_PATH"

# 检查PATH设置
if [[ ":$PATH:" != *":$USER_BIN_DIR:"* ]]; then
    echo ""
    echo "⚠️  注意：$USER_BIN_DIR 不在PATH中"
    echo ""
    echo "请将以下内容添加到您的shell配置文件中:"
    echo ""
    if [ "$SHELL" = "/bin/zsh" ] || [ "$SHELL" = "/usr/bin/zsh" ]; then
        echo "echo 'export PATH=\"\$HOME/.local/bin:\$PATH\"' >> ~/.zshrc"
        echo "source ~/.zshrc"
    else
        echo "echo 'export PATH=\"\$HOME/.local/bin:\$PATH\"' >> ~/.bashrc"
        echo "source ~/.bashrc"
    fi
    echo ""
    echo "或者临时使用："
    echo "export PATH=\"\$HOME/.local/bin:\$PATH\""
else
    echo "✅ PATH配置正确"
fi

echo ""
echo "🎉 安装完成！"
echo ""
echo "使用方法："
echo "1. 在任意目录下执行: ai_cli"
echo "2. 使用 /load filename.py 加载当前目录的文件"
echo "3. 使用 /load *.py 加载当前目录所有Python文件"
echo ""
echo "测试安装："
echo "cd /tmp && ai_cli --help"
echo ""

# 验证安装
if [ -x "$LINK_PATH" ]; then
    echo "✅ ai_cli命令安装成功"
    
    # 如果PATH包含用户bin目录，测试命令
    if [[ ":$PATH:" == *":$USER_BIN_DIR:"* ]]; then
        echo "🧪 测试命令..."
        if ai_cli --help > /dev/null 2>&1; then
            echo "✅ ai_cli命令测试成功"
        else
            echo "⚠️  ai_cli命令测试失败，请检查依赖"
        fi
    fi
else
    echo "❌ ai_cli命令安装失败"
    exit 1
fi
