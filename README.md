# 🤖 AI CLI - Cursor Chat模拟器

## 📁 项目概述

这是一个强大的AI代码助手工具，模拟Cursor编辑器的Chat功能，支持DeepSeek-V3模型，提供智能代码分析、生成和问答服务。

## 🗂️ 文件结构

```
AI_CLI/
├── README.md                      # 本文件 - 项目说明
├── cursor_chat_simulator.py       # 🎯 主程序 - AI Chat模拟器
├── cursor_chat_config.json        # ⚙️ 配置文件 - API设置
├── cursor_chat_example.py         # 📝 示例程序
├── cursor_chat_使用说明.md        # 📖 详细使用说明
├── quick_start.py                 # 🚀 快速启动脚本
├── test_connection.py             # 🔌 API连接测试
├── test_multiload.py              # 📁 多文件加载测试
├── 多文件加载使用说明.md          # 📚 多文件加载文档
└── install_cursor_chat.sh         # 📦 安装脚本
```

## 🚀 快速开始

### 1. 环境设置
```bash
# 设置API密钥
export DEEPSEEK_API_KEY='def8dc271beb4a6989ffbfe322caefb0'

# 或者使用配置文件
cp cursor_chat_config.json my_config.json
# 编辑 my_config.json 中的配置
```

### 2. 安装全局命令（推荐）
```bash
cd AI_CLI
./install_global_ai_cli.sh
```

安装后，在任意目录下都可以使用：
```bash
ai_cli                    # 在当前目录启动AI助手
```

### 3. 启动方式

#### 方式1：全局命令（推荐）
```bash
cd your_project_directory
ai_cli                    # 在任意目录下启动
```

#### 方式2：快速启动
```bash
cd AI_CLI
./quick_start.py
```

#### 方式3：直接启动
```bash
cd AI_CLI
python3 cursor_chat_simulator.py
```

#### 方式4：命令行模式
```bash
ai_cli -m "请帮我分析这段代码"         # 全局命令
# 或
cd AI_CLI
python3 cursor_chat_simulator.py -m "请帮我分析这段代码"
```

#### 方式5：批量文件加载模式 ⭐ **新功能**
```bash
# 加载多个文件进行分析
ai_cli --load-files main.py config.py utils.py -m "分析这些核心文件"

# 使用通配符加载
ai_cli --load-files "*.py" -m "分析所有Python文件"

# 加载多个目录
ai_cli --load-dirs src tests docs -m "全面分析项目"

# 混合加载文件和目录
ai_cli --load-files main.py --load-dirs src tests -m "分析项目架构"
```

#### 方式6：使用配置文件
```bash
ai_cli --config /path/to/config.json
```

## 🧪 功能测试

### 测试API连接
```bash
cd AI_CLI
python3 test_connection.py
```

### 测试多文件加载
```bash
cd AI_CLI
python3 test_multiload.py --test
```

## 💡 核心功能

### 1. 🗨️ 智能对话
- 代码分析和解释
- 编程问题解答
- 技术概念说明
- 代码生成和优化建议

### 2. 📁 文件上下文管理（支持相对路径）
```
/load main.py                    # 加载当前目录的文件
/load file1.py file2.py          # 加载多个文件
/load *.py                       # 当前目录通配符加载
/load src/*.py                   # 子目录通配符加载
/load **/*.py                    # 递归加载
/context                         # 查看已加载文件
/clearctx                        # 清除文件上下文
```

### 3. 🔧 高级功能
```
/help                            # 查看帮助
/loaddir <目录>                  # 加载目录
/save <文件>                     # 保存对话
/model <模型名>                  # 切换模型
/clear                           # 清除历史
/quit                            # 退出程序
```

## ⚙️ 配置说明

### 环境变量
```bash
export DEEPSEEK_API_KEY='your-api-key'    # DeepSeek API密钥
export OPENAI_API_KEY='your-api-key'      # 或OpenAI兼容密钥
```

### 配置文件 (cursor_chat_config.json)
```json
{
  "api_key": "def8dc271beb4a6989ffbfe322caefb0",
  "model": "DeepSeek-V3",
  "base_url": "https://maas-apigateway.dt.zte.com.cn/model/deepseek-671b/v1/"
}
```

### 命令行参数
```bash
python3 cursor_chat_simulator.py \
  --api-key your-key \
  --model DeepSeek-V3 \
  --base-url https://api.deepseek.com/v1/ \
  --config config.json \
  --load-file main.py \
  --load-dir src/
```

## 📚 使用场景

### 1. 项目代码分析（在项目目录下）
```bash
cd /path/to/your/project
ai_cli
```
在AI_CLI中：
```
/load *.py                      # 加载所有Python文件
/load src/**/*.py               # 递归加载src目录的Python文件
请分析我的项目结构和代码质量
```

### 2. 调试和问题诊断
```bash
cd /path/to/problem/directory
ai_cli
```
在AI_CLI中：
```
/load error_file.py log.txt
这个错误是什么原因造成的？
```

### 3. 学习和教育
```bash
cd /path/to/tutorial/code
ai_cli
```
在AI_CLI中：
```
/load main.py utils.py
请解释这段代码的工作原理
```

### 4. 代码重构
```bash
cd /path/to/legacy/project
ai_cli
```
在AI_CLI中：
```
/load legacy_code.py
如何重构这段代码使其更现代化？
```

## 🔧 故障排除

### 1. API连接问题
```bash
# 测试连接
python3 test_connection.py

# 检查配置
cat cursor_chat_config.json
```

### 2. 导入错误
- 确保在AI_CLI目录中运行
- 检查Python路径设置
- 验证依赖库安装

### 3. 文件加载问题
```bash
# 测试文件加载
python3 test_multiload.py --test

# 查看使用示例
python3 test_multiload.py
```

## 📋 依赖要求

```bash
pip install openai colorama
```

## 🤝 贡献和支持

- 📖 查看 `cursor_chat_使用说明.md` 获取详细使用指南
- 📁 查看 `多文件加载使用说明.md` 了解文件管理功能
- 🐛 问题反馈和功能建议欢迎提出

## 📝 更新日志

- ✅ DeepSeek-V3 API支持
- ✅ 多文件批量加载
- ✅ 通配符和递归匹配
- ✅ 文件上下文管理
- ✅ 配置文件支持
- ✅ 完整的测试套件

---

🎉 **享受AI辅助编程的乐趣！**
