# OpenAI API代理配置指南

## 🌐 问题说明

当您看到以下错误时，说明您的地区不被OpenAI直接支持：
```
Error code: 403 - {'error': {'code': 'unsupported_country_region_territory', 'message': 'Country, region, or territory not supported'}}
```

## ✅ 解决方案

### 修复后的ai_cli自动代理配置

我已经修复了ai_cli脚本，现在它会：
- **自动检测OpenAI API使用**：当检测到 `api.openai.com` 或 `gpt-` 开头的模型时
- **自动设置HTTP代理**：使用您的公司代理 `http://proxyhk.zte.com.cn:80`
- **保持DeepSeek API正常**：不使用OpenAI时仍取消代理

## 🚀 正确的使用方法

### 1. 修正您的命令

您之前的命令有几个问题，下面是修正版本：

```bash
# ❌ 错误的命令（您之前使用的）
ai_cli --api-key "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" --model "gpt-5" --base-url "https://api.openai.com/v1/chat/completions" -m '你用的哪个模型'

# ✅ 正确的命令
ai_cli --api-key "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" --model "gpt-4o" --base-url "https://api.openai.com/v1" -m '你用的哪个模型'
```

### 2. 修正说明

- ❌ `--model "gpt-5"` → ✅ `--model "gpt-4o"` （GPT-5还未发布）
- ❌ `--base-url "https://api.openai.com/v1/chat/completions"` → ✅ `--base-url "https://api.openai.com/v1"`

### 3. 可用的OpenAI模型

```bash
# 最新模型（推荐）
ai_cli --api-key "your-key" --model "gpt-4o" --base-url "https://api.openai.com/v1" -m "测试消息"

# GPT-4 Turbo
ai_cli --api-key "your-key" --model "gpt-4-turbo" --base-url "https://api.openai.com/v1" -m "测试消息"

# 标准GPT-4
ai_cli --api-key "your-key" --model "gpt-4" --base-url "https://api.openai.com/v1" -m "测试消息"

# 经济实惠的选择
ai_cli --api-key "your-key" --model "gpt-3.5-turbo" --base-url "https://api.openai.com/v1" -m "测试消息"
```

## 🔧 手动代理配置（备用方法）

如果自动代理配置不工作，您可以手动设置：

### 方法1：环境变量
```bash
export http_proxy=http://proxyhk.zte.com.cn:80
export https_proxy=http://proxyhk.zte.com.cn:80
unset all_proxy

ai_cli --api-key "your-key" --model "gpt-4o" --base-url "https://api.openai.com/v1" -m "测试消息"
```

### 方法2：一次性命令
```bash
http_proxy=http://proxyhk.zte.com.cn:80 https_proxy=http://proxyhk.zte.com.cn:80 ai_cli --api-key "your-key" --model "gpt-4o" --base-url "https://api.openai.com/v1" -m "测试消息"
```

## 📋 完整示例

### 分析代码文件
```bash
ai_cli \
  --api-key "sk-your-actual-key-here" \
  --model "gpt-4o" \
  --base-url "https://api.openai.com/v1" \
  --load-files "*.py" \
  -m "分析这些Python文件的功能和结构"
```

### 交互模式
```bash
ai_cli \
  --api-key "sk-your-actual-key-here" \
  --model "gpt-4o" \
  --base-url "https://api.openai.com/v1"

# 然后在交互模式中：
# /load main.py
# 请帮我优化这个代码
```

## 🧪 测试代理配置

运行此命令测试代理是否工作：

```bash
ai_cli --api-key "sk-your-key" --model "gpt-4o" --base-url "https://api.openai.com/v1" -m "Hello, are you working?"
```

如果看到 `🌐 检测到OpenAI API使用，配置代理设置...` 消息，说明代理配置已激活。

## 🔒 安全提示

1. **保护API密钥**：不要在公共场所或文档中暴露真实的API密钥
2. **代理安全**：确认代理服务器是受信任的
3. **成本控制**：OpenAI API按使用量计费，注意控制成本

## ❓ 常见问题

### Q: 为什么要设置代理？
A: OpenAI API在某些地区有访问限制，需要通过代理服务器访问。

### Q: 代理会影响DeepSeek API吗？
A: 不会，ai_cli会自动检测API类型并相应配置代理。

### Q: 如何获取OpenAI API密钥？
A: 访问 https://platform.openai.com/api-keys 创建账户并生成API密钥。

### Q: GPT-5什么时候发布？
A: GPT-5尚未正式发布，目前最新的是GPT-4o。

## 🆘 故障排除

如果仍然出现问题：

1. **检查API密钥**：确保密钥有效且有余额
2. **检查网络**：确认代理服务器可访问
3. **检查参数**：确认base-url和model名称正确
4. **查看日志**：注意ai_cli输出的代理配置消息

## 📞 获取帮助

如果问题持续存在，请检查：
- API密钥是否有效
- 账户是否有余额
- 网络连接是否正常
- 代理服务器是否可用
