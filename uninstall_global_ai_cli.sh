#!/bin/bash
# AI_CLI全局卸载脚本

echo "🗑️  AI_CLI全局卸载脚本"
echo "=" * 40

# 用户bin目录
USER_BIN_DIR="$HOME/.local/bin"
LINK_PATH="$USER_BIN_DIR/ai_cli"

# 检查ai_cli命令是否存在
if [ -L "$LINK_PATH" ] || [ -f "$LINK_PATH" ]; then
    echo "🔍 找到ai_cli命令: $LINK_PATH"
    
    # 显示链接信息（如果是符号链接）
    if [ -L "$LINK_PATH" ]; then
        LINK_TARGET="$(readlink "$LINK_PATH")"
        echo "📎 符号链接目标: $LINK_TARGET"
    fi
    
    # 删除命令
    rm -f "$LINK_PATH"
    echo "✅ ai_cli命令已删除"
else
    echo "ℹ️  ai_cli命令未安装或已删除"
fi

# 检查是否还有其他ai_cli相关文件
echo ""
echo "🔍 检查其他可能的ai_cli安装..."

# 检查常见的系统路径
SYSTEM_PATHS=("/usr/local/bin/ai_cli" "/usr/bin/ai_cli")
for path in "${SYSTEM_PATHS[@]}"; do
    if [ -f "$path" ]; then
        echo "⚠️  发现系统级安装: $path"
        echo "   需要管理员权限删除: sudo rm $path"
    fi
done

# 检查PATH中的ai_cli
if command -v ai_cli > /dev/null 2>&1; then
    AI_CLI_LOCATION="$(which ai_cli)"
    echo "⚠️  ai_cli仍在PATH中: $AI_CLI_LOCATION"
    echo "   请手动删除或检查其他安装位置"
else
    echo "✅ ai_cli命令已从PATH中移除"
fi

echo ""
echo "🎉 卸载完成！"
echo ""
echo "注意："
echo "- AI_CLI源文件仍在原位置，只是移除了全局命令"
echo "- 如果需要完全删除，请手动删除AI_CLI目录"
echo "- PATH设置保持不变（可能对其他工具有用）"
