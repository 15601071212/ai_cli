# 使用OpenAI GPT模型指南

## 基本用法

### 使用您自己的OpenAI API Key和GPT-5模型

```bash
ai_cli \
  --api-key "your-openai-api-key-here" \
  --model "gpt-5" \
  --base-url "https://api.openai.com/v1" \
  --load-files "your_file.py" \
  -m "您的问题"
```

### 实际示例

```bash
# 使用GPT-4o（目前可用的最新模型）
ai_cli \
  --api-key "sk-proj-your-api-key-here" \
  --model "gpt-4o" \
  --base-url "https://api.openai.com/v1" \
  --load-files cursor_chat_simulator.py \
  -m "这个项目的主要功能是什么？"

# 使用GPT-4 Turbo
ai_cli \
  --api-key "sk-proj-your-api-key-here" \
  --model "gpt-4-turbo" \
  --base-url "https://api.openai.com/v1" \
  --load-files cursor_chat_simulator.py \
  -m "分析这个代码的架构"

# 如果GPT-5已发布，使用GPT-5
ai_cli \
  --api-key "sk-proj-your-api-key-here" \
  --model "gpt-5" \
  --base-url "https://api.openai.com/v1" \
  --load-files cursor_chat_simulator.py \
  -m "优化这个代码"
```

## 环境变量方式

### 设置环境变量（一次设置，重复使用）

```bash
# 设置环境变量
export OPENAI_API_KEY="sk-proj-your-api-key-here"

# 然后可以简化命令
ai_cli \
  --model "gpt-4o" \
  --base-url "https://api.openai.com/v1" \
  --load-files cursor_chat_simulator.py \
  -m "您的问题"
```

## 配置文件方式

### 创建OpenAI配置文件

```bash
# 创建OpenAI专用配置文件
cat > openai_config.json << 'EOF'
{
  "api_key": "sk-proj-your-api-key-here",
  "model": "gpt-4o",
  "base_url": "https://api.openai.com/v1",
  "description": {
    "api_key": "您的OpenAI API密钥",
    "model": "使用的OpenAI模型",
    "base_url": "OpenAI API的基础URL"
  }
}
EOF

# 使用配置文件
ai_cli \
  --config openai_config.json \
  --load-files cursor_chat_simulator.py \
  -m "您的问题"
```

## 可用的OpenAI模型

目前OpenAI提供的主要模型：

- `gpt-4o` - 最新的GPT-4 Omni模型
- `gpt-4-turbo` - GPT-4 Turbo模型
- `gpt-4` - 标准GPT-4模型
- `gpt-3.5-turbo` - GPT-3.5 Turbo模型

**注意：** GPT-5目前尚未正式发布，请使用 `gpt-4o` 作为最新模型。

## 交互模式

如果不使用 `-m` 参数，会进入交互模式：

```bash
ai_cli \
  --api-key "sk-proj-your-api-key-here" \
  --model "gpt-4o" \
  --base-url "https://api.openai.com/v1"

# 然后在交互模式中：
# /load your_file.py
# 您好，请分析这个文件
```

## 参数说明

- `--api-key`: 您的OpenAI API密钥
- `--model`: 要使用的模型名称
- `--base-url`: OpenAI API的基础URL（固定为 https://api.openai.com/v1）
- `--load-files`: 加载文件到上下文
- `--load-dirs`: 加载目录到上下文
- `-m, --message`: 直接发送消息（非交互模式）
- `--config`: 使用配置文件

## 获取OpenAI API Key

1. 访问 https://platform.openai.com/api-keys
2. 登录您的OpenAI账户
3. 点击 "Create new secret key"
4. 复制生成的API密钥（格式：sk-proj-...）

## 计费提醒

使用OpenAI API会产生费用，请确保：
- 您的账户有足够余额
- 了解不同模型的定价
- 合理使用以控制成本
