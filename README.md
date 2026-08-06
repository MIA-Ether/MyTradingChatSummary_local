# MyTradingChatSummary

本地微信群聊总结工具（独立版，不依赖微信解密 DLL）。

你只需要：
1. 导出微信群聊 HTML
2. 安装 Ollama
3. 运行本项目
4. 打开网页生成总结

> 仅供学习研究，不构成投资建议。请注意隐私与合规。

---

## 适合谁

- 会一点电脑基础操作
- 想本地总结微信群消息
- 不想配置复杂解密环境

---

## 你需要准备

### 1. Python
- 建议 Python 3.10 或以上
- 官网：https://www.python.org/downloads/
- 安装时勾选 `Add Python to PATH`

### 2. Ollama
- 官网：https://ollama.com
- 安装后打开终端运行：

```bash
ollama run qwen2.5:3b
