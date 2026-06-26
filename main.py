import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import os

URL = "https://nationaltoday.com/today/"

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

def get_events():
    r = requests.get(URL, timeout=15)
    soup = BeautifulSoup(r.text, "html.parser")

    items = soup.find_all(["h3", "h2"])

    events = []
    for i in items:
        text = i.get_text(strip=True)
        if text and len(text) > 4:
            events.append(text)

    seen = set()
    clean = []
    for e in events:
        if e not in seen:
            seen.add(e)
            clean.append(e)

    return clean[:10]


def send_telegram(events):
    tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

    text = f"📅 Tomorrow Holidays ({tomorrow})\n\n"
    if events:
        text += "\n".join([f"• {e}" for e in events])
    else:
        text += "No events found"

    text += f"\n\nSource: {URL}"

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": text
    })


if __name__ == "__main__":
    events = get_events()
    send_telegram(events)
