# 📊 ai_cli 多文件分析指南

## 🎯 方法概览

使用`ai_cli`进行多文件分析有以下几种方法：

1. **命令行预加载** - 启动时直接指定文件
2. **交互模式加载** - 启动后使用`/load`命令
3. **组合模式** - 预加载 + 交互式补充
4. **一键分析** - 命令行直接发送分析任务

## 🚀 方法1：命令行预加载文件

### 基本语法
```bash
ai_cli --load-file file1.py --load-file file2.py -m "分析任务"
```

### 实际示例
```bash
# 在项目目录下
cd ~/your-project

# 预加载多个文件并发送分析任务
ai_cli --load-file main.py --load-file utils.py --load-file config.py \
      -m "请分析这些文件的架构设计，找出潜在的改进点"

# 加载目录和文件的组合
ai_cli --load-dir src/ --load-file README.md \
      -m "分析项目结构和文档的一致性"
```

## 🎮 方法2：交互模式多文件加载

### 启动后逐步加载
```bash
# 启动ai_cli
cd ~/your-project
ai_cli
```

在AI_CLI交互界面中：
```
/load main.py utils.py config.py          # 一次加载多个文件
/load src/*.py                            # 使用通配符
/load tests/test_*.py                     # 加载测试文件
/context                                  # 查看已加载文件
请分析这些代码的质量和架构设计
```

### 分步骤加载分析
```
# 先加载核心文件
/load main.py core.py

# 查看当前上下文
/context

# 分析核心架构
请分析核心模块的设计模式

# 继续加载相关文件
/load utils.py helpers.py

# 进行更全面的分析
现在请分析整体代码的耦合度和可维护性
```

## 🔥 方法3：通配符批量加载

### 常用通配符模式
```bash
# 在项目目录启动
cd ~/python-project
ai_cli
```

在AI_CLI中使用通配符：
```
# 加载所有Python文件
/load *.py

# 加载特定模式的文件
/load src/**/*.py tests/**/*.py

# 加载多种文件类型
/load *.py *.js *.md

# 加载特定前缀的文件
/load api_*.py model_*.py

# 递归加载所有代码文件
/load **/*.{py,js,ts,java}
```

## 📋 方法4：项目级别分析

### 完整项目分析流程
```bash
# 1. 进入项目目录
cd ~/complex-project

# 2. 启动ai_cli
ai_cli

# 3. 分阶段加载分析
# 第一阶段：核心架构
/load main.py app.py __init__.py
请分析项目的入口点和主要架构

# 第二阶段：业务逻辑
/load models/*.py views/*.py controllers/*.py
分析业务逻辑的组织和数据流

# 第三阶段：工具和配置
/load utils/*.py config/*.py settings.py
分析工具函数和配置管理

# 第四阶段：测试代码
/load tests/**/*.py
分析测试覆盖率和测试质量

# 最终全面分析
/context
请基于以上所有代码，给出项目的整体评估和改进建议
```

## 🎯 具体使用场景

### 场景1：代码审查
```bash
cd ~/code-review-project
ai_cli --load-file feature.py --load-file tests/test_feature.py \
      -m "请审查这个新功能的代码质量，包括：1)代码规范 2)测试覆盖 3)潜在bug 4)性能问题"
```

### 场景2：架构分析
```bash
cd ~/architecture-project
ai_cli
```
```
/load src/core/*.py
/load src/services/*.py
/load src/models/*.py
请分析这个项目的架构设计：
1. 分层是否合理
2. 依赖关系是否清晰
3. 是否遵循SOLID原则
4. 有哪些改进建议
```

### 场景3：性能优化
```bash
cd ~/performance-project
ai_cli --load-file slow_module.py --load-file profiling_results.txt \
      -m "根据性能分析结果，请建议如何优化这个模块的性能"
```

### 场景4：重构建议
```bash
cd ~/legacy-project
ai_cli
```
```
/load legacy_code.py old_utils.py
/load modern_example.py
请对比分析legacy代码和现代代码的差异，提供重构建议：
1. 哪些部分需要重构
2. 如何逐步迁移
3. 需要注意的风险点
```

### 场景5：Bug调试
```bash
cd ~/buggy-project
ai_cli --load-file buggy_file.py --load-file error.log --load-file test_case.py \
      -m "根据错误日志和测试用例，帮我找出bug的原因并提供修复方案"
```

## 🛠️ 高级技巧

### 技巧1：分层加载分析
```bash
# 逐层深入分析
ai_cli
```
```
# 先看整体结构
/load *.py
请概述项目的整体结构

# 再看具体实现
/load src/**/*.py
深入分析具体实现细节

# 最后看测试和文档
/load tests/*.py *.md
分析测试质量和文档完整性
```

### 技巧2：对比分析
```bash
ai_cli
```
```
/load version1/*.py
/load version2/*.py
请对比这两个版本的差异，分析：
1. 功能变化
2. 性能影响
3. 维护性改进
```

### 技巧3：模块化分析
```bash
ai_cli
```
```
# 分别分析各个模块
/load auth/*.py
分析认证模块的安全性

/clearctx
/load payment/*.py
分析支付模块的可靠性

/clearctx
/load user/*.py
分析用户模块的数据处理
```

## 📊 实用命令组合

### 快速项目分析
```bash
# 一键加载所有代码文件
cd ~/project && ai_cli -m "$(echo '请分析项目代码质量：
1. 代码规范和风格
2. 架构设计合理性  
3. 潜在的安全问题
4. 性能优化建议
5. 可维护性评估')" --load-dir src/ --load-file *.py
```

### 文档和代码一致性检查
```bash
ai_cli --load-file README.md --load-file docs/*.md --load-dir src/ \
      -m "检查文档与代码实现的一致性，指出不匹配的地方"
```

### 测试覆盖率分析
```bash
ai_cli --load-dir src/ --load-dir tests/ \
      -m "分析测试覆盖率，找出缺少测试的模块和函数"
```

## 💡 最佳实践

1. **分阶段加载** - 避免一次加载过多文件
2. **使用/context** - 定期查看已加载的文件
3. **清理上下文** - 使用`/clearctx`清理不需要的文件
4. **具体化问题** - 提出明确的分析要求
5. **保存结果** - 使用`/save`保存重要的分析结果

---

## 🎉 开始使用

现在您可以根据具体需求选择合适的方法来使用ai_cli进行多文件分析了！
