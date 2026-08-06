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
第一次会下载模型，完成后输入 /bye 退出。
3. 微信群聊 HTML 导出
本工具不负责解密微信数据库。
你需要先用其他工具把群聊导出成 HTML 文件夹，且目录中应包含：
textconversations/
  某个群/
    messages.html

安装与启动
1. 下载本项目

点击右上角 Code → Download ZIP
解压到任意目录，例如：
D:\MyTradingChatSummary

2. 安装依赖
在项目目录打开终端，执行：
Bashpip install -r requirements.txt
3. 启动服务
Bashpython app.py
看到：
textUvicorn running on http://127.0.0.1:10392
表示成功。
4. 打开网页
浏览器访问：
texthttp://127.0.0.1:10392
或双击 summary.html

如何使用

在网页输入 HTML 导出文件夹完整路径
例如：
D:\exports\wechat_chat_export_xxx
点击「生成今日完整复盘」
等待完成后可：
查看各群总结
下载 Markdown
尝试保存图片


导出目录中会自动生成带时间戳的报告文件。

常见问题
1. 提示请求失败

先确认 python app.py 正在运行
确认地址是 http://127.0.0.1:10392

2. 调用 Ollama 失败

先运行：ollama run qwen2.5:3b
确认 Ollama 后台服务已启动

3. 找不到 conversations

你的导出目录结构不对
需要包含 conversations 文件夹

4. 保存图片失败

可用「下载 Markdown」代替


免责声明

本项目仅供学习与研究
不提供投资建议
请自行确保数据来源与使用合法合规
