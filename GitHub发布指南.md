# AI_CLI项目GitHub发布指南

## 📋 准备工作

### 1. 设置Git用户信息（如果尚未设置）
```bash
git config --global user.name "您的GitHub用户名"
git config --global user.email "您的GitHub邮箱"
```

## 📦 本地Git仓库设置

### 2. 查看当前状态
```bash
# 查看Git状态
git status

# 添加所有文件（已创建.gitignore，会自动排除敏感文件）
git add -A

# 查看将要提交的文件
git status
```

### 3. 提交代码
```bash
git commit -m "🚀 Initial commit: AI_CLI - Cursor Chat模拟器

特性:
- 支持DeepSeek和OpenAI API
- 多文件批量加载
- 交互式和命令行模式
- 全局ai_cli命令
- 通配符文件匹配
- 代理自动修复"
```

## 🌐 创建GitHub仓库

### 4. 在GitHub网站创建新仓库

1. 访问 https://github.com
2. 点击右上角的 "+" → "New repository"
3. 设置仓库信息：
   - **Repository name**: `AI_CLI` 或 `cursor-chat-simulator`
   - **Description**: `🤖 AI代码助手 - 支持DeepSeek和OpenAI的命令行AI工具`
   - **Public/Private**: 选择公开或私有
   - **不要勾选** "Add a README file"、".gitignore"、"license"（我们已经有了）
4. 点击 "Create repository"

### 5. 连接本地仓库到GitHub

```bash
# 添加GitHub远程仓库（替换YOUR_USERNAME为您的GitHub用户名）
git remote add origin https://github.com/YOUR_USERNAME/AI_CLI.git

# 设置主分支（推荐使用main）
git branch -M main

# 推送到GitHub
git push -u origin main
```

## 📋 README.md更新建议

建议更新README.md文件，添加以下内容：

```markdown
# 🤖 AI_CLI - Cursor Chat模拟器

一个强大的命令行AI助手工具，支持DeepSeek和OpenAI API，提供类似Cursor编辑器的AI代码分析功能。

## ✨ 主要特性

- 🚀 **多API支持**: 兼容DeepSeek和OpenAI API
- 📁 **智能文件加载**: 支持单文件、多文件、目录和通配符批量加载
- 💬 **双模式交互**: 命令行直接模式和交互式对话模式
- 🌍 **全局命令**: 可在任意目录下使用ai_cli命令
- 🔧 **自动修复**: 自动处理代理配置和环境问题
- ⚙️ **灵活配置**: 支持配置文件、环境变量和命令行参数

## 🚀 快速开始

### 安装依赖
\`\`\`bash
pip install openai colorama
\`\`\`

### 配置API密钥
\`\`\`bash
# 复制示例配置文件
cp cursor_chat_config.example.json cursor_chat_config.json

# 编辑配置文件，填入您的API密钥
vim cursor_chat_config.json
\`\`\`

### 使用示例
\`\`\`bash
# 分析单个文件
ai_cli --load-files main.py -m "分析这个代码的功能"

# 使用OpenAI API
ai_cli --api-key "sk-proj-your-key" --model "gpt-4o" --base-url "https://api.openai.com/v1" --load-files main.py -m "优化这个代码"

# 批量加载多个文件
ai_cli --load-files "*.py" "docs/*.md" -m "总结项目功能"

# 交互模式
ai_cli
\`\`\`

## 📖 详细文档

- [OpenAI GPT使用指南](OpenAI_GPT使用指南.md)
- [多文件加载说明](多文件加载使用说明.md)
- [全局安装指南](全局ai_cli使用指南.md)
- [问题修复指南](问题修复总结.md)

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License
```

## 🏷️ 创建Release（可选）

### 6. 创建第一个Release

1. 在GitHub仓库页面点击 "Releases"
2. 点击 "Create a new release"
3. 设置版本：
   - **Tag version**: `v1.0.0`
   - **Release title**: `🚀 AI_CLI v1.0.0 - 首个稳定版本`
   - **描述**: 
     ```
     ## 🎉 首个稳定版本发布！
     
     ### ✨ 主要特性
     - ✅ 支持DeepSeek和OpenAI API
     - ✅ 多文件批量加载功能
     - ✅ 全局ai_cli命令
     - ✅ 交互式和命令行模式
     - ✅ 自动代理配置修复
     
     ### 📦 安装方式
     \`\`\`bash
     git clone https://github.com/YOUR_USERNAME/AI_CLI.git
     cd AI_CLI
     pip install openai colorama
     cp cursor_chat_config.example.json cursor_chat_config.json
     # 编辑配置文件添加API密钥
     \`\`\`
     
     ### 🚀 使用示例
     \`\`\`bash
     ai_cli --load-files "*.py" -m "分析项目结构"
     \`\`\`
     ```
4. 点击 "Publish release"

## 📊 GitHub仓库优化

### 7. 添加标签和描述

在仓库设置中添加：
- **Topics**: `ai`, `openai`, `deepseek`, `cli-tool`, `code-analysis`, `python`
- **Description**: `🤖 AI代码助手 - 支持DeepSeek和OpenAI的命令行AI工具`

### 8. 创建GitHub Actions（可选）

可以添加自动化测试和发布流程。

## 🔒 安全提示

- ✅ API密钥已添加到.gitignore，不会被上传
- ✅ 提供了示例配置文件供用户参考
- ✅ 文档中包含安全使用说明

## 📞 完成后

发布完成后，您可以：
1. 分享GitHub仓库链接
2. 在README中添加安装和使用说明
3. 创建Issues模板
4. 添加贡献指南
5. 考虑添加CI/CD流程

祝您发布顺利！🎉
