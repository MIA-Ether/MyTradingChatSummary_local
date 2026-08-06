# MyTradingChatSummary

> 🧠 基于本地大模型的微信群聊 AI 总结与复盘工具
> Export WeChat Chat → Local AI Analysis → Personal Knowledge Report

一个简单、隐私友好的微信群聊总结工具。

无需配置复杂的微信数据库解密环境，只需要：

```
微信群聊 HTML 导出文件
          ↓
      MyTradingChatSummary
          ↓
      Ollama 本地 AI
          ↓
    自动生成总结报告
```

适用于：

* 📈 交易信息群复盘
* 📚 学习资料群整理
* 💬 社群知识沉淀
* 🧠 个人信息管理

> ⚠️ 本项目仅用于学习与研究，不构成任何投资建议。
> 使用过程中请遵守相关平台规则，并注意聊天数据隐私保护。

---

# ✨ 项目特点

## 🔒 本地 AI 推理

所有聊天内容默认在本地处理：

```
聊天记录
   ↓
你的电脑
   ↓
Ollama 本地模型
   ↓
总结报告
```

无需上传聊天记录到第三方 AI 服务。

---

## 🚀 极简使用流程

只需要四步：

### 1️⃣ 导出微信群聊 HTML

使用任意支持 HTML 导出的微信聊天记录工具。

目录示例：

```
conversations/
 └── 某个微信群/
      └── messages.html
```

---

### 2️⃣ 安装 Ollama

下载：

https://ollama.com

运行模型：

```bash
ollama run qwen2.5:3b
```

首次运行会自动下载模型。

完成后：

```
/bye
```

退出。

---

### 3️⃣ 启动项目

下载项目：

```
Code → Download ZIP
```

解压：

```
D:\MyTradingChatSummary
```

进入项目目录：

```bash
cd MyTradingChatSummary
```

安装依赖：

```bash
pip install -r requirements.txt
```

启动：

```bash
python app.py
```

看到：

```
Uvicorn running on http://127.0.0.1:10392
```

说明启动成功。

---

### 4️⃣ 开始生成总结

浏览器打开：

```
http://127.0.0.1:10392
```

或者：

```
summary.html
```

输入微信群 HTML 导出目录：

例如：

```
D:\exports\wechat_chat_export_xxx
```

点击：

```
生成今日完整复盘
```

等待 AI 分析完成。

你将获得：

✅ 分群总结
✅ 核心观点提炼
✅ 时间线整理
✅ Markdown 报告导出

---

# 📋 使用场景

## 📈 交易群复盘

自动整理：

* 市场观点
* 个股讨论
* 新闻信息
* 投资逻辑

## 📚 学习群整理

提取：

* 重要知识点
* 课程讨论
* 资料分享

## 🌐 社群知识库

长期积累：

```
微信群消息

↓

每日总结

↓

个人知识库

↓

未来 AI 检索
```

---

# 🛠️ 环境要求

## Python

要求：

```
Python 3.10+
```

下载：

https://www.python.org/downloads/

安装时建议勾选：

```
Add Python to PATH
```

---

## Ollama

要求：

安装：

https://ollama.com

推荐模型：

```
qwen2.5:3b
```

---

# 📁 项目结构

```
MyTradingChatSummary

├── app.py
├── summary.html
├── requirements.txt

├── src/
│
└── README.md

```

---

# ❓ 常见问题

## 1. 网页提示请求失败

检查：

* 是否运行：

```bash
python app.py
```

* 是否访问：

```
http://127.0.0.1:10392
```

---

## 2. Ollama 调用失败

确认：

```bash
ollama run qwen2.5:3b
```

并确保 Ollama 服务正在运行。

---

## 3. 找不到 conversations 文件夹

说明导出的聊天记录结构不符合要求。

正确格式：

```
导出目录

└── conversations

    └── 群名称

        └── messages.html
```

---

## 4. 图片保存失败

由于浏览器截图依赖可能失败：

推荐：

```
下载 Markdown
```

作为主要保存方式。

---

# 🔐 隐私说明

本项目不会主动上传聊天记录。

但是：

* 请确认你拥有处理聊天数据的权限
* 不要公开分享包含他人隐私的信息
* 使用第三方导出工具时注意安全

---

# 🚧 Roadmap

* [ ] 支持更多本地模型
* [ ] 自动识别交易观点
* [ ] 接入 RAG 长期知识库
* [ ] 自动生成每日情报日报
* [ ] Obsidian / Notion 同步
* [ ] 多用户 Web 管理

---

# 🙏 致谢

感谢开源社区提供的相关工具与生态：

* Ollama
* Qwen
* 微信聊天数据导出工具

---

如果这个项目对你有帮助，欢迎 ⭐ Star 支持。
