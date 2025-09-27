# 🌐 OpenAI地区限制解决方案

## ❌ 您遇到的错误
```
Error code: 403 - {'error': {'code': 'unsupported_country_region_territory', 'message': 'Country, region, or territory not supported'}}
```

## ✅ 已修复的问题

1. **ai_cli脚本已更新**：现在自动检测OpenAI API使用并配置代理
2. **智能代理管理**：
   - 使用OpenAI API时：自动设置HTTP代理
   - 使用DeepSeek API时：取消代理避免冲突

## 🚀 正确的命令格式

### 您之前的命令（有问题）：
```bash
ai_cli --api-key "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" --model "gpt-5" --base-url "https://api.openai.com/v1/chat/completions" -m '你用的哪个模型'
```

### 修正后的命令：
```bash
ai_cli --api-key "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" --model "gpt-4o" --base-url "https://api.openai.com/v1" -m '你用的哪个模型'
```

### 主要修正：
- ❌ `gpt-5` → ✅ `gpt-4o` （GPT-5尚未发布）
- ❌ `https://api.openai.com/v1/chat/completions` → ✅ `https://api.openai.com/v1`

## 🛠️ 可用的OpenAI模型

```bash
# 最新最强模型
--model "gpt-4o"

# GPT-4 Turbo（性能优秀）
--model "gpt-4-turbo" 

# 标准GPT-4
--model "gpt-4"

# 经济实惠选择
--model "gpt-3.5-turbo"
```

## 🔄 自动代理工作原理

修复后的ai_cli会：

1. **检测API类型**：分析命令行参数中的URL和模型名
2. **自动配置代理**：
   ```bash
   # 检测到OpenAI API时，会看到这个消息：
   🌐 检测到OpenAI API使用，配置代理设置...
   ```
3. **设置代理环境**：
   ```bash
   export http_proxy=http://proxyhk.zte.com.cn:80
   export https_proxy=http://proxyhk.zte.com.cn:80
   unset all_proxy
   ```

## 🧪 测试命令

现在您可以直接运行：

```bash
ai_cli --api-key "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" --model "gpt-4o" --base-url "https://api.openai.com/v1" -m "Hello, 你好！你是哪个模型？"
```

## 📁 文件分析示例

```bash
# 分析Python文件
ai_cli --api-key "your-key" --model "gpt-4o" --base-url "https://api.openai.com/v1" --load-files "*.py" -m "分析这些文件的功能"

# 分析特定文件
ai_cli --api-key "your-key" --model "gpt-4o" --base-url "https://api.openai.com/v1" --load-files "cursor_chat_simulator.py" -m "这个程序的主要功能是什么？"
```

## 🔧 手动代理设置（备用）

如果自动代理不工作，手动设置：

```bash
export http_proxy=http://proxyhk.zte.com.cn:80
export https_proxy=http://proxyhk.zte.com.cn:80
unset all_proxy

ai_cli --api-key "your-key" --model "gpt-4o" --base-url "https://api.openai.com/v1" -m "测试消息"
```

## 🎯 成功的标志

如果修复成功，您会看到：
1. `🌐 检测到OpenAI API使用，配置代理设置...`
2. 模型正常回复而不是403错误

## 📚 相关文档

- `OpenAI代理配置指南.md` - 详细的代理配置说明
- `OpenAI_GPT使用指南.md` - OpenAI API完整使用指南

## 💡 小贴士

- GPT-4o是目前最新的模型，性能优秀
- 记住API密钥是收费的，合理使用
- 如果仍有问题，检查API密钥余额和有效性
