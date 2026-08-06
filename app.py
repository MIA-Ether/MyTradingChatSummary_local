"""独立版微信群聊总结服务（无需 native dll）"""

import re
import json
import time
from pathlib import Path
from typing import Optional
from datetime import datetime
import urllib.request

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI(title="MyTradingChatSummary", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:3b"
CHUNK_SIZE = 9000
MAX_TOKENS_CHUNK = 900
MAX_TOKENS_GROUP = 1400
MAX_TOKENS_FINAL = 2200


class SummaryRequest(BaseModel):
    export_path: str
    model: Optional[str] = MODEL


def call_ollama(prompt: str, model: str, max_tokens: int = 1200) -> str:
    data = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.2, "num_predict": max_tokens},
    }
    req = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=420) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            return result.get("response", "").strip()
    except Exception as e:
        return f"[模型调用失败: {e}]"


def extract_messages_with_time(html: str) -> list:
    messages = []
    pattern = re.compile(
        r'data-render-type="text"[^>]*?title="([^"]+)"[^>]*>.*?'
        r'<div class="text-\[11px\] text-gray-500[^"]*"[^>]*>(.*?)</div>.*?'
        r'<div class="[^"]*msg-bubble[^"]*"[^>]*>(.*?)</div>',
        re.DOTALL | re.IGNORECASE,
    )
    for m in pattern.finditer(html):
        time_str = m.group(1).strip()
        sender = re.sub(r"<[^>]+>", "", m.group(2)).strip()
        content = re.sub(r"<[^>]+>", "", m.group(3)).strip()
        content = re.sub(r"\s+", " ", content)
        if content and len(content) > 1 and not content.startswith("http"):
            line = f"[{time_str}] {sender}：{content}" if sender else f"[{time_str}] {content}"
            messages.append(line)

    if len(messages) < 5:
        alt = re.compile(
            r'data-wce-date="([^"]+)"[^>]*title="([^"]*)"[^>]*>.*?'
            r'<div class="[^"]*msg-bubble[^"]*"[^>]*>(.*?)</div>',
            re.DOTALL | re.IGNORECASE,
        )
        for m in alt.finditer(html):
            date, title, content = m.group(1), m.group(2), m.group(3)
            content = re.sub(r"<[^>]+>", "", content).strip()
            content = re.sub(r"\s+", " ", content)
            if content and len(content) > 1 and not content.startswith("http"):
                time_str = title if title else date
                messages.append(f"[{time_str}] {content}")
    return messages


def summarize_long_text(text: str, group_name: str, model: str) -> str:
    if len(text) <= CHUNK_SIZE:
        prompt = f"""请对下面这个微信群的聊天记录做详细总结。
群名：{group_name}

要求输出：
## {group_name}
### 时间线要点（按时间段）
### 有价值信息/观点
### 资源或工具
### 其他说明

记录如下：
{text}
"""
        return call_ollama(prompt, model, MAX_TOKENS_GROUP)

    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start : start + CHUNK_SIZE])
        start += CHUNK_SIZE

    chunk_summaries = []
    for i, chunk in enumerate(chunks, 1):
        p = f"""这是群【{group_name}】的第 {i}/{len(chunks)} 部分聊天记录，请简要总结这段时间主要讨论了什么、有哪些关键信息：
{chunk}
"""
        s = call_ollama(p, model, MAX_TOKENS_CHUNK)
        chunk_summaries.append(f"【第{i}段】{s}")
        time.sleep(0.4)

    merge_prompt = f"""下面是群【{group_name}】分多段总结的结果，请合并成一份完整、连贯的群总结：

{chr(10).join(chunk_summaries)}

请输出完整结构：
## {group_name}
### 时间线要点
### 有价值信息/观点
### 资源或工具
### 其他说明
"""
    return call_ollama(merge_prompt, model, MAX_TOKENS_GROUP)


@app.get("/api/health")
def health():
    return {"ok": True, "service": "MyTradingChatSummary", "version": "1.0.0"}


@app.get("/api/trading-summary/ping")
def ping():
    return {"ok": True, "message": "standalone trading-summary is working", "version": "1.0.0"}


@app.post("/api/trading-summary/generate")
def generate_summary(req: SummaryRequest):
    export_dir = Path(req.export_path)
    if not export_dir.exists() or not export_dir.is_dir():
        raise HTTPException(status_code=400, detail=f"导出文件夹不存在: {req.export_path}")

    conv_dir = export_dir / "conversations"
    if not conv_dir.exists():
        raise HTTPException(status_code=400, detail="未找到 conversations 文件夹")

    model = req.model or MODEL
    all_group_results = []
    process_log = []
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    for folder in sorted(conv_dir.iterdir()):
        if not folder.is_dir():
            continue

        group_name = folder.name
        html_file = folder / "messages.html"
        if not html_file.exists():
            htmls = list(folder.glob("*.html"))
            html_file = htmls[0] if htmls else None

        if not html_file:
            result = f"## {group_name}\n本群未找到消息文件，已跳过。\n"
            all_group_results.append(result)
            process_log.append(f"{group_name}: 无消息文件")
            continue

        try:
            html = html_file.read_text(encoding="utf-8", errors="ignore")
            msgs = extract_messages_with_time(html)
            if not msgs:
                result = f"## {group_name}\n本群提取到的文字消息极少（多为表情、图片或系统消息），无实质讨论内容可总结。\n"
                all_group_results.append(result)
                process_log.append(f"{group_name}: 无有效文字")
                continue

            text = "\n".join(msgs)
            process_log.append(f"{group_name}: {len(msgs)} 条消息")
            summary = summarize_long_text(text, group_name, model)
            all_group_results.append(summary)
        except Exception as e:
            result = f"## {group_name}\n处理时出错：{e}\n"
            all_group_results.append(result)
            process_log.append(f"{group_name}: 出错 {e}")

    if not all_group_results:
        raise HTTPException(status_code=400, detail="没有任何群被成功处理")

    detail_path = export_dir / f"Ollama_各群完整总结_{stamp}.md"
    detail_path.write_text("\n\n" + "=" * 60 + "\n\n".join(all_group_results), encoding="utf-8")

    final_prompt = f"""下面是所有群的完整总结，请生成一份像正式报告一样的综合总报告，必须覆盖每一个群（即使某群没有实质内容也要简要提及）：

{chr(10).join(all_group_results)}

请输出：
# 微信多群聊综合分析报告

## 一、处理概况
（说明共处理了哪些群，哪些有实质内容，哪些较少）

## 二、各群核心内容
（每个群用简洁但完整的段落概括）

## 三、跨群重要信息与资源汇总

## 四、整体观察与值得关注的点
"""
    final_report = call_ollama(final_prompt, model, MAX_TOKENS_FINAL)
    final_path = export_dir / f"Ollama_综合完整报告_{stamp}.md"
    final_path.write_text(final_report, encoding="utf-8")

    return {
        "ok": True,
        "export_path": str(export_dir),
        "process_log": process_log,
        "groups_processed": len(all_group_results),
        "detail_file": str(detail_path),
        "final_report_file": str(final_path),
        "final_report": final_report,
        "detail_summaries": all_group_results,
        "timestamp": stamp,
    }


@app.get("/")
def index():
    html_path = Path(__file__).resolve().parent / "summary.html"
    if html_path.exists():
        return FileResponse(str(html_path))
    return {"message": "summary.html not found, please open summary.html directly"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=10392)