import asyncio
import json
import os
from datetime import datetime, timedelta, timezone
from collections import defaultdict
from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.tl.functions.channels import GetForumTopicsRequest

# === Загружаем .env ===
load_dotenv()

api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")
group_link = os.getenv("GROUP_LINK")
tz_name = os.getenv("TIMEZONE", "Asia/Tashkent")

def extract_topic_title(msgs):
    """
    Возвращает текст первого осмысленного сообщения в цепочке
    """
    for m in msgs:
        if m.text and not m.text.startswith("`") and len(m.text.strip()) > 10:
            return m.text[:80].replace("\n", " ")
    return f"Thread {msgs[0].id}"

async def analyze_chat():
    async with TelegramClient("session_name", api_id, api_hash) as client:
        chat = await client.get_entity(group_link)
        one_week_ago = datetime.now(timezone.utc) - timedelta(days=7)

        messages = []
        async for msg in client.iter_messages(chat, offset_date=one_week_ago, reverse=True):
            if msg.date < one_week_ago or not msg.sender_id:
                continue
            messages.append(msg)

        # группировка по датам и темам
        days_summary = defaultdict(lambda: defaultdict(list))
        for msg in messages:
            date_str = msg.date.strftime("%Y-%m-%d")
            topic_id = msg.reply_to.reply_to_top_id if msg.reply_to else msg.id
            days_summary[date_str][topic_id].append(msg)

        # Получаем список форумных топиков (если чат — форум)
        topic_titles = {}
        try:
            topics = await client(GetForumTopicsRequest(channel=chat, offset_date=None, offset_id=0, offset_topic=0, limit=100))
            for t in topics.topics:
                topic_titles[t.id] = t.title
        except Exception as e:
            print("ℹ️ Не удалось получить названия тем (возможно, это не форум):", e)

        report = {"timezone": tz_name, "days": []}

        for date, threads in days_summary.items():
            thread_list = []
            for topic_id, msgs in threads.items():
                if len(msgs) < 2:
                    continue
                users = set(m.sender_id for m in msgs if m.sender_id)
                title = topic_titles.get(topic_id, extract_topic_title(msgs))
                thread_list.append({
                    "topic": title,
                    "messages": len(msgs),
                    "users": len(users)
                })

            thread_list.sort(key=lambda x: x["messages"], reverse=True)
            if thread_list:
                report["days"].append({
                    "date": date,
                    "threads": thread_list
                })

        with open("report.json", "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

        print("✅ Отчёт создан: report.json")

if __name__ == "__main__":
    asyncio.run(analyze_chat())