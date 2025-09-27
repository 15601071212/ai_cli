# 🔧 修复 ai_cli 命令问题

## 🐛 问题诊断

**报错信息**: `ai_cli: command not found`

**根本原因**: PATH环境变量没有正确设置到shell配置文件中

## ✅ 解决方案

### 已完成的修复步骤：

1. **符号链接检查** ✅
   ```bash
   ls -la $HOME/.local/bin/ai_cli
   # 结果：符号链接正常存在
   ```

2. **PATH设置修复** ✅
   ```bash
   echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
   # 已将PATH设置添加到.bashrc文件
   ```

## 🚀 立即生效方法

### 方法1：重新加载配置文件（推荐）
```bash
source ~/.bashrc
```

### 方法2：重新打开终端
关闭当前终端窗口，重新打开一个新的终端

### 方法3：手动导出PATH（临时）
```bash
export PATH="$HOME/.local/bin:$PATH"
ai_cli --help  # 测试命令
```

## 🧪 验证修复结果

执行以下命令验证ai_cli是否正常工作：

```bash
# 1. 检查命令是否可找到
which ai_cli

# 2. 测试帮助命令
ai_cli --help

# 3. 在任意目录下测试
cd ~/
ai_cli --help
```

## 📋 预期输出

修复成功后，执行`ai_cli --help`应该看到：

```
🚀 启动AI助手 - Cursor Chat模拟器
📁 当前工作目录: /your/current/directory
🤖 AI_CLI位置: /home/liurui/AutoCenter/lib/ztesw/thirdparty/AI_CLI
==========================================

usage: cursor_chat_simulator.py [-h] [--api-key API_KEY] [--model MODEL]
                                [--base-url BASE_URL] [--work-dir WORK_DIR]
                                [--message MESSAGE] [--load-file LOAD_FILE]
                                [--load-dir LOAD_DIR] [--config CONFIG]

Cursor Chat功能模拟器
...
```

## 💡 为什么会出现这个问题？

1. **安装脚本提醒了PATH设置** - 但需要手动执行
2. **新shell会话** - 没有加载更新的环境变量
3. **配置文件更新** - 需要重新source或重启shell

## 🎯 一键测试脚本

创建测试文件验证功能：

```bash
# 创建测试目录和文件
mkdir -p /tmp/ai_cli_test
cd /tmp/ai_cli_test
echo 'print("Hello AI!")' > test.py

# 测试ai_cli功能
ai_cli -m "分析这个简单的Python文件" --load-file test.py

# 清理
rm -rf /tmp/ai_cli_test
```

---

## 🎉 修复完成

现在您应该可以在任意目录下使用`ai_cli`命令了！

**常用命令：**
- `ai_cli` - 在当前目录启动AI助手
- `ai_cli -m "消息"` - 直接发送消息
- `ai_cli --help` - 查看帮助信息
