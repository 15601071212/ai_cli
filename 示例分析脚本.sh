#!/bin/bash
# AI_CLI 多文件分析示例脚本

echo "🚀 AI_CLI 多文件分析示例"
echo "========================="

# 确保PATH正确设置
export PATH="$HOME/.local/bin:$PATH"

# 检查ai_cli是否可用
if ! command -v ai_cli &> /dev/null; then
    echo "❌ ai_cli命令未找到，请先安装并设置PATH"
    echo "运行: source ~/.bashrc"
    exit 1
fi

echo "✅ ai_cli命令可用"
echo ""

# 示例1：代码质量分析
echo "📊 示例1：Python项目代码质量分析"
echo "-----------------------------------"
cat << 'EOF'
# 在Python项目目录下执行：
cd /path/to/python/project
ai_cli --load-file main.py --load-file utils.py --load-file config.py \
      -m "请分析这些Python文件的代码质量，包括：
1. 代码规范和PEP8遵循情况
2. 函数和类的设计合理性
3. 错误处理和异常管理
4. 性能优化建议
5. 安全性问题"
EOF
echo ""

# 示例2：架构设计分析
echo "🏗️ 示例2：项目架构设计分析"
echo "-----------------------------"
cat << 'EOF'
# 分步骤分析项目架构：
cd /path/to/project
ai_cli

# 在AI_CLI交互界面中：
/load src/core/*.py src/models/*.py
/load src/services/*.py src/controllers/*.py
/context
请分析这个项目的架构设计：
1. 分层架构是否清晰
2. 模块间的依赖关系
3. 是否遵循设计模式
4. 代码的可扩展性
5. 改进建议
EOF
echo ""

# 示例3：Bug调试分析
echo "🐛 示例3：Bug调试和错误分析"
echo "----------------------------"
cat << 'EOF'
# 加载相关文件进行Bug分析：
cd /path/to/buggy/project
ai_cli --load-file error_module.py \
      --load-file error.log \
      --load-file test_case.py \
      -m "根据错误日志和测试用例，请帮我：
1. 找出bug的根本原因
2. 分析错误的传播路径
3. 提供具体的修复方案
4. 建议如何避免类似问题"
EOF
echo ""

# 示例4：性能优化分析
echo "⚡ 示例4：性能优化分析"
echo "---------------------"
cat << 'EOF'
# 性能相关文件分析：
cd /path/to/performance/project
ai_cli

# 在AI_CLI中：
/load slow_functions.py
/load performance_test.py
/load profiling_results.txt
请分析性能问题并提供优化建议：
1. 识别性能瓶颈
2. 算法和数据结构优化
3. 内存使用优化
4. I/O操作改进
5. 并发处理建议
EOF
echo ""

# 示例5：测试覆盖率分析
echo "🧪 示例5：测试覆盖率和质量分析"
echo "-------------------------------"
cat << 'EOF'
# 测试相关分析：
cd /path/to/project
ai_cli --load-dir src/ --load-dir tests/ \
      -m "请分析测试覆盖率和测试质量：
1. 哪些模块缺少测试
2. 测试用例的完整性
3. 测试的有效性
4. 建议添加的测试类型
5. 测试框架使用是否合理"
EOF
echo ""

# 示例6：重构建议分析
echo "🔄 示例6：代码重构建议"
echo "---------------------"
cat << 'EOF'
# 重构分析：
cd /path/to/legacy/project
ai_cli

# 在AI_CLI中：
/load legacy_module.py old_utils.py
/load modern_example.py best_practices.py
对比分析legacy代码和现代化代码，提供重构路线图：
1. 识别需要重构的代码
2. 重构的优先级排序
3. 逐步重构的实施计划
4. 风险评估和缓解措施
5. 重构后的预期收益
EOF
echo ""

# 示例7：文档一致性检查
echo "📚 示例7：文档与代码一致性检查"
echo "-----------------------------"
cat << 'EOF'
# 文档一致性分析：
cd /path/to/project
ai_cli --load-file README.md \
      --load-file docs/*.md \
      --load-dir src/ \
      -m "检查文档与代码实现的一致性：
1. API文档是否与代码匹配
2. 示例代码是否能正常运行
3. 安装和使用说明是否准确
4. 缺少的文档内容
5. 文档改进建议"
EOF
echo ""

# 示例8：多语言项目分析
echo "🌐 示例8：多语言项目分析"
echo "-----------------------"
cat << 'EOF'
# 多语言项目分析：
cd /path/to/multi/lang/project
ai_cli

# 在AI_CLI中：
/load backend/*.py
/load frontend/*.js frontend/*.ts
/load config/*.json config/*.yaml
分析多语言项目的整体架构：
1. 前后端接口设计
2. 数据传输格式
3. 配置管理策略
4. 错误处理机制
5. 部署和维护建议
EOF
echo ""

echo "💡 使用提示："
echo "1. 首先确保在正确的项目目录下"
echo "2. 根据分析目标选择合适的文件"
echo "3. 提出具体明确的分析要求"
echo "4. 可以分阶段进行深入分析"
echo "5. 使用/save命令保存重要结果"
echo ""

echo "🎯 开始您的代码分析之旅吧！"
