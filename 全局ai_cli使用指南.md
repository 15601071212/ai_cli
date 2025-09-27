# 🌍 全局 ai_cli 命令使用指南

## 🎯 功能特性

现在`ai_cli`命令支持在任意路径下执行，并能够智能识别当前工作目录，让您可以直接使用文件名加载当前目录的文件！

### ✨ 核心特性

- 🌍 **全局访问** - 在任意目录下都可以执行`ai_cli`命令
- 📁 **智能路径** - 自动识别启动目录，支持相对路径文件加载
- 🔍 **通配符支持** - 支持`*.py`、`**/*.py`等通配符模式
- 🚀 **即开即用** - 无需切换目录，在项目目录下直接启动

## 📦 安装步骤

### 1. 安装全局命令
```bash
cd /home/liurui/AutoCenter/lib/ztesw/thirdparty/AI_CLI
./install_global_ai_cli.sh
```

### 2. 设置PATH环境变量
```bash
# 添加到.bashrc或.zshrc
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### 3. 验证安装
```bash
ai_cli --help
```

## 🚀 使用方法

### 基本用法
```bash
# 在任意项目目录下
cd /path/to/your/project
ai_cli                    # 启动AI助手

# 命令行模式
ai_cli -m "请分析这个项目"

# 指定配置文件
ai_cli --config config.json
```

### 文件加载示例

#### 1. 加载当前目录文件
```bash
cd /my/python/project
ai_cli
```
在AI_CLI中：
```
/load main.py                   # 直接使用文件名
/load utils.py config.py        # 加载多个文件
/load *.py                      # 加载所有Python文件
```

#### 2. 加载子目录文件
```bash
cd /my/web/project
ai_cli
```
在AI_CLI中：
```
/load src/*.js                  # 加载src目录的JS文件
/load src/**/*.py               # 递归加载Python文件
/load tests/test_*.py           # 加载测试文件
```

#### 3. 复杂项目分析
```bash
cd /complex/project
ai_cli
```
在AI_CLI中：
```
/load *.py *.js *.ts            # 加载多种类型文件
/load src/**/*.py tests/**/*.py # 加载源码和测试
/context                        # 查看已加载文件
请分析这个项目的架构和代码质量
```

## 📋 实际使用场景

### 场景1：快速代码审查
```bash
cd ~/projects/my-app
ai_cli
```
```
/load **/*.py
请帮我审查这些代码，找出潜在问题
```

### 场景2：调试问题
```bash
cd ~/problematic-project
ai_cli
```
```
/load error.log main.py
这个错误应该如何修复？
```

### 场景3：学习开源项目
```bash
cd ~/downloads/opensource-project
ai_cli
```
```
/load README.md
/load src/*.py
请解释这个项目的核心功能和实现原理
```

### 场景4：代码重构
```bash
cd ~/legacy-code
ai_cli
```
```
/load old_module.py
如何将这个模块重构为更现代的代码？
```

## 🔧 高级功能

### 命令行参数
```bash
# 指定工作目录
ai_cli --work-dir /other/project

# 预加载文件
ai_cli --load-file main.py --load-dir src/

# 使用自定义API
ai_cli --api-key your-key --model DeepSeek-V3
```

### 配置文件使用
创建项目特定配置：
```json
{
  "api_key": "your-key",
  "model": "DeepSeek-V3",
  "work_dir": "/path/to/project"
}
```

使用配置：
```bash
ai_cli --config project-config.json
```

## 💡 使用技巧

### 1. 项目工作流
```bash
# 开始新的分析会话
cd ~/my-project
ai_cli

# 在AI_CLI中
/load *.py                      # 快速加载主要文件
/load tests/*.py                # 加载测试文件
请分析代码覆盖率和测试质量
```

### 2. 批量文件分析
```bash
# 分析整个代码库
/load **/*.py **/*.js **/*.ts
/context                        # 确认加载的文件
请分析这个多语言项目的架构
```

### 3. 特定模块分析
```bash
# 只分析特定模块
/load src/auth/*.py
/load tests/test_auth.py
请分析认证模块的安全性
```

## ⚠️ 注意事项

1. **文件大小** - 避免加载过大的文件，可能影响性能
2. **通配符使用** - `**/*.py`会递归搜索，注意文件数量
3. **相对路径** - 所有相对路径都基于启动`ai_cli`时的目录
4. **配置管理** - 可以为不同项目创建不同的配置文件

## 🆚 对比：全局命令 vs 本地启动

| 功能 | 全局命令 (`ai_cli`) | 本地启动 | 优势 |
|------|-------------------|----------|------|
| 启动便利性 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | 任意目录启动 |
| 相对路径支持 | ⭐⭐⭐⭐⭐ | ⭐⭐ | 自动识别工作目录 |
| 文件加载 | 直接使用文件名 | 需要完整路径 | 更加直观 |
| 项目分析 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | 无缝集成项目工作流 |

## 🔄 卸载

如需卸载全局命令：
```bash
cd /home/liurui/AutoCenter/lib/ztesw/thirdparty/AI_CLI
./uninstall_global_ai_cli.sh
```

---

🎉 **现在您可以在任何地方享受智能AI代码助手的便利了！**
