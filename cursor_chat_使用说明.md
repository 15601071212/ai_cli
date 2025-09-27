# Cursor Chat模拟器使用说明

## 概述

这是一个使用OpenAI API模拟Cursor AI编辑器Chat功能的Python工具。它可以帮助您在自动化脚本中集成AI代码助手功能，实现代码分析、生成和问题解答。

## 功能特性

- ✅ 支持多轮对话
- ✅ 代码文件上下文加载
- ✅ 目录批量加载
- ✅ 交互式命令行界面
- ✅ 对话历史保存
- ✅ 多种AI模型支持
- ✅ 自定义API端点
- ✅ 配置文件支持

## 安装依赖

```bash
pip install openai colorama
```

## 快速开始

### 1. 设置API密钥

```bash
# 方法1：环境变量
export OPENAI_API_KEY="your-api-key-here"

# 方法2：配置文件
cp cursor_chat_config.json my_config.json
# 编辑 my_config.json，填入你的API密钥
```

### 2. 基本使用

```bash
# 启动交互模式
python cursor_chat_simulator.py

# 使用配置文件
python cursor_chat_simulator.py --config my_config.json

# 直接发送消息（非交互模式）
python cursor_chat_simulator.py -m "请解释这段Python代码的功能"

# 加载文件并询问
python cursor_chat_simulator.py --load-file example.py -m "这段代码有什么问题？"

# 加载整个目录
python cursor_chat_simulator.py --load-dir ./src
```

## 交互式命令

在交互模式下，可以使用以下命令：

| 命令 | 说明 | 示例 |
|------|------|------|
| `/help` | 显示帮助信息 | `/help` |
| `/quit` | 退出程序 | `/quit` |
| `/load <file>` | 加载文件到上下文 | `/load main.py` |
| `/loaddir <dir>` | 加载目录中的代码文件 | `/loaddir ./src` |
| `/context` | 显示当前上下文信息 | `/context` |
| `/clear` | 清除对话历史 | `/clear` |
| `/clearctx` | 清除文件上下文 | `/clearctx` |
| `/save <file>` | 保存对话到文件 | `/save conversation.json` |
| `/model <name>` | 切换AI模型 | `/model gpt-4` |

## 配置选项

### 命令行参数

```bash
python cursor_chat_simulator.py [选项]

选项:
  --api-key API_KEY    OpenAI API密钥
  --model MODEL        使用的模型 (默认: gpt-3.5-turbo)
  --base-url URL       API基础URL (用于自定义端点)
  --message MESSAGE    直接发送消息 (非交互模式)
  --load-file FILE     加载文件到上下文
  --load-dir DIR       加载目录到上下文
  --config CONFIG      配置文件路径
```

### 配置文件格式

```json
{
  "api_key": "your-api-key",
  "model": "gpt-3.5-turbo",
  "base_url": "https://api.openai.com/v1",
  "max_tokens": 2000,
  "temperature": 0.7,
  "supported_extensions": [".py", ".js", ".ts", ".java"],
  "max_file_size": 1048576,
  "max_context_files": 50
}
```

## 使用示例

### 示例1：代码审查

```bash
# 加载项目文件
python cursor_chat_simulator.py --load-dir ./my_project

# 然后在交互模式中询问：
# "请审查这些代码，找出潜在的问题和改进建议"
```

### 示例2：代码生成

```bash
python cursor_chat_simulator.py -m "请生成一个Python函数，用于计算两个日期之间的天数差"
```

### 示例3：自动化脚本集成

```python
#!/usr/bin/env python3
from cursor_chat_simulator import CursorChatSimulator

# 创建AI助手实例
ai = CursorChatSimulator(api_key="your-key")

# 加载项目文件
ai.load_directory_context("./src")

# 自动代码审查
response = ai.chat("请分析这些代码的质量，提供改进建议")
print(response)

# 生成测试代码
response = ai.chat("为主要函数生成单元测试代码")
print(response)
```

## 支持的文件类型

默认支持以下文件扩展名：
- Python: `.py`
- JavaScript/TypeScript: `.js`, `.ts`
- Java: `.java`
- C/C++: `.c`, `.cpp`, `.h`
- Go: `.go`
- Rust: `.rs`
- Ruby: `.rb`
- PHP: `.php`
- Web: `.html`, `.css`
- 配置文件: `.json`, `.xml`, `.yaml`, `.yml`
- 文档: `.md`, `.txt`

## 常见问题

### Q: 如何使用自定义的AI服务端点？

A: 使用 `--base-url` 参数或在配置文件中设置 `base_url`：

```bash
python cursor_chat_simulator.py --base-url "https://your-custom-endpoint.com/v1"
```

### Q: 如何处理大型项目？

A: 分批加载文件，避免一次性加载太多文件：

```bash
# 只加载特定类型的文件
python cursor_chat_simulator.py --load-dir ./src
/loaddir ./tests  # 在交互模式中逐步加载
```

### Q: 如何保存和重用对话？

A: 使用 `/save` 命令保存对话，然后可以查看历史记录：

```bash
/save my_conversation.json
```

### Q: 支持哪些AI模型？

A: 支持OpenAI的所有聊天模型，如：
- `gpt-3.5-turbo`
- `gpt-4`
- `gpt-4-turbo`
- 以及兼容OpenAI API的其他模型

## 注意事项

1. **API费用**：使用OpenAI API会产生费用，请注意控制使用量
2. **文件大小**：避免加载过大的文件，可能会超出API的token限制
3. **隐私安全**：不要将敏感代码发送给外部API
4. **网络连接**：需要稳定的网络连接访问API服务

## 故障排除

### 错误：无法连接到API

1. 检查网络连接
2. 验证API密钥是否正确
3. 确认API端点URL是否正确

### 错误：token限制

1. 减少加载的文件数量
2. 清除对话历史：`/clear`
3. 使用支持更多token的模型

### 错误：文件编码问题

工具会自动尝试多种编码格式，如果仍然失败：
1. 检查文件是否为文本文件
2. 尝试转换文件编码为UTF-8

## 扩展开发

您可以基于 `CursorChatSimulator` 类开发自己的功能：

```python
class MyAIAssistant(CursorChatSimulator):
    def analyze_code_quality(self, file_path):
        self.load_file_context(file_path)
        return self.chat("请分析这段代码的质量并给出评分")
    
    def generate_documentation(self, file_path):
        self.load_file_context(file_path)
        return self.chat("请为这段代码生成详细的文档")
```

## 更新日志

- v1.0.0: 初始版本，支持基本的对话和文件加载功能
- 支持多轮对话、文件上下文、交互式界面
- 配置文件支持、对话保存功能

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request来改进这个工具。
