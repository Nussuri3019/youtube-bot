import os
import feedparser
import requests

CHANNEL_ID = os.environ["CHANNEL_ID"]
WEBHOOK_URL = os.environ["WEBHOOK_URL"]
STATE_FILE = "last_video.txt"
RSS_URL = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"

def get_last_video_id():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return f.read().strip()
    return None

def save_last_video_id(video_id):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        f.write(video_id)

def main():
    feed = feedparser.parse(RSS_URL)
    if not feed.entries:
        print("ไม่พบข้อมูลคลิปจาก RSS Feed")
        return

    latest = feed.entries[0]
    video_id = latest.yt_videoid
    video_title = latest.title
    video_link = latest.link
    last_id = get_last_video_id()

    if last_id is None:
        save_last_video_id(video_id)
        print(f"บันทึกคลิปล่าสุดเริ่มต้นแล้ว: {video_title}")
        return

    if video_id != last_id:
        payload = {
            "content": f"@everyone คลิปใหม่มาแล้ว! 🎬\n**{video_title}**\n{video_link}"
        }
        response = requests.post(WEBHOOK_URL, json=payload, timeout=15)
        response.raise_for_status()
        save_last_video_id(video_id)
        print(f"ส่งแจ้งเตือนสำเร็จ: {video_title}")
    else:
        print("ยังไม่มีคลิปใหม่")

if __name__ == "__main__":
    main()
