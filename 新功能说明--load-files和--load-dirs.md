# 🎉 新功能说明：--load-files 和 --load-dirs

## 📋 功能概述

ai_cli 现已支持更强大的文件和目录批量加载功能：

- **`--load-files`** - 替代原来的 `--load-file`，支持加载一个或多个文件
- **`--load-dirs`** - 替代原来的 `--load-dir`，支持加载一个或多个目录

## ✨ 新功能特性

### 🔄 参数变化
| 旧参数 | 新参数 | 支持数量 | 通配符支持 |
|--------|--------|----------|------------|
| `--load-file` | `--load-files` | 一个或多个 | ✅ 支持 |
| `--load-dir` | `--load-dirs` | 一个或多个 | ❌ 不适用 |

### 🎯 主要改进
1. **批量文件加载** - 一次加载多个文件
2. **批量目录加载** - 一次加载多个目录
3. **通配符展开** - 支持 `*.py`、`src/*.js` 等模式
4. **混合加载** - 可同时指定文件和目录
5. **智能处理** - 自动判断使用单文件还是批量加载逻辑

## 🚀 使用方法

### 单文件加载
```bash
# 基本用法（与原来兼容）
ai_cli --load-files main.py --message "分析这个文件"

# 等效于原来的
# ai_cli --load-file main.py --message "分析这个文件"
```

### 多文件加载
```bash
# 加载多个指定文件
ai_cli --load-files main.py config.py utils.py \
      --message "请分析这些核心文件的架构设计"

# 使用通配符加载
ai_cli --load-files "*.py" \
      --message "分析当前目录所有Python文件"

# 混合通配符
ai_cli --load-files "src/*.py" "tests/test_*.py" \
      --message "分析源码和测试文件"
```

### 单目录加载
```bash
# 基本用法（与原来兼容）
ai_cli --load-dirs src --message "分析源码目录"

# 等效于原来的
# ai_cli --load-dir src --message "分析源码目录"
```

### 多目录加载
```bash
# 加载多个目录
ai_cli --load-dirs src tests docs \
      --message "全面分析项目的代码、测试和文档"

# 指定不同路径的目录
ai_cli --load-dirs ./src ../lib /path/to/external \
      --message "分析多个位置的代码"
```

### 混合加载（文件+目录）
```bash
# 同时加载文件和目录
ai_cli --load-files main.py config.py \
      --load-dirs src tests \
      --message "请全面分析这个项目：
1. 主程序和配置文件
2. 源码结构和测试覆盖率
3. 整体架构建议"
```

## 📊 实际使用示例

### 场景1：Web项目全面分析
```bash
cd ~/my-web-project
ai_cli --load-files package.json README.md \
      --load-dirs src public tests \
      --message "分析这个Web项目的整体结构、依赖管理和代码质量"
```

### 场景2：Python包开发分析
```bash
cd ~/my-python-package  
ai_cli --load-files setup.py requirements.txt \
      --load-files "*.py" \
      --load-dirs tests docs \
      --message "评估这个Python包的：
1. 包结构和配置
2. 代码质量和规范
3. 测试覆盖率
4. 文档完整性"
```

### 场景3：多语言项目分析
```bash
cd ~/fullstack-project
ai_cli --load-files "*.json" "*.yaml" \
      --load-dirs backend frontend shared \
      --message "分析全栈项目的：
1. 配置管理策略
2. 前后端架构设计
3. 共享代码组织
4. 部署和维护建议"
```

### 场景4：特定文件类型分析
```bash
# 只分析配置文件
ai_cli --load-files "*.json" "*.yaml" "*.toml" "*.ini" \
      --message "分析项目的配置管理"

# 只分析测试文件
ai_cli --load-files "**/test_*.py" "**/test*.js" \
      --message "评估测试质量和覆盖率"

# 只分析文档文件
ai_cli --load-files "*.md" "*.rst" \
      --load-dirs docs \
      --message "检查文档的完整性和准确性"
```

## 🎯 高级用法技巧

### 1. 相对路径支持
```bash
# 当前目录
ai_cli --load-files main.py utils.py

# 子目录
ai_cli --load-files src/app.py src/models.py

# 父目录
ai_cli --load-files ../shared/common.py

# 绝对路径
ai_cli --load-files /path/to/important/file.py
```

### 2. 通配符模式
```bash
# 基本通配符
ai_cli --load-files "*.py"          # 当前目录Python文件
ai_cli --load-files "test_*.py"     # 测试文件
ai_cli --load-files "api_*.py"      # API文件

# 目录通配符
ai_cli --load-files "src/*.py"      # src目录Python文件
ai_cli --load-files "*/main.py"     # 各子目录的main.py

# 递归通配符  
ai_cli --load-files "**/test_*.py"  # 递归搜索测试文件
ai_cli --load-files "src/**/*.js"   # src下所有JavaScript文件

# 多类型文件
ai_cli --load-files "*.{py,js,ts}"  # 多种编程语言文件
```

### 3. 分阶段分析
```bash
# 第一阶段：核心文件
ai_cli --load-files main.py app.py \
      --message "分析核心架构" \
      > analysis_1.txt

# 第二阶段：工具文件
ai_cli --load-files utils.py helpers.py \
      --message "分析工具函数设计" \
      > analysis_2.txt

# 第三阶段：测试文件
ai_cli --load-dirs tests \
      --message "分析测试质量" \
      > analysis_3.txt
```

## 🔄 迁移指南

### 从旧版本迁移
```bash
# 旧用法 → 新用法
--load-file main.py     →  --load-files main.py
--load-dir src          →  --load-dirs src

# 批量操作（新功能）
单个文件 → 多个文件        →  --load-files file1.py file2.py file3.py  
单个目录 → 多个目录        →  --load-dirs src tests docs
混合加载                  →  --load-files main.py --load-dirs src
```

### 兼容性说明
- ✅ **向前兼容** - 单文件/单目录用法完全兼容
- ✅ **功能增强** - 新增多文件/多目录支持
- ✅ **通配符支持** - 新增通配符展开功能
- ❌ **旧参数废弃** - `--load-file` 和 `--load-dir` 已移除

## 🧪 测试验证

新功能已通过完整测试：
- ✅ 单文件加载测试
- ✅ 多文件加载测试  
- ✅ 通配符文件加载测试
- ✅ 单目录加载测试
- ✅ 多目录加载测试
- ✅ 混合加载测试
- ✅ 帮助信息测试

## 📈 性能优化

新功能包含以下性能优化：
1. **智能路由** - 单文件用原始方法，多文件用批量方法
2. **去重处理** - 自动去除重复文件路径
3. **错误恢复** - 单个文件失败不影响其他文件加载
4. **进度显示** - 多目录加载显示处理进度

## 🎉 开始使用

立即体验新功能：

```bash
# 快速测试
cd /tmp/demo_project
ai_cli --load-files "*.py" --load-dirs src tests \
      --message "请全面分析这个项目的代码质量和架构设计"
```

---

**🚀 升级完成！享受更强大的ai_cli文件加载功能！**
