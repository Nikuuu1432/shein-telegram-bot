import time
import requests
from bs4 import BeautifulSoup
from telegram.ext import Updater

# ================= CONFIG =================
BOT_TOKEN = "8031793259:AAHtqQjDY77sW2wowpSHCGks3IUmItyWkMY"
CHAT_ID = "6681234998"

COLLECTION_URL = "https://www.sheinindia.in/c/sverse-5939-37961"
CHECK_INTERVAL = 120  # seconds
# =========================================

updater = Updater(BOT_TOKEN, use_context=True)
bot = updater.bot

seen_products = set()

def send(msg):
    bot.send_message(chat_id=CHAT_ID, text=msg)

print("🚀 SHEINVERSE RESTOCK BOT STARTED")
send("✅ SHEINVERSE restock monitor is LIVE")

while True:
    try:
        r = requests.get(COLLECTION_URL, headers={
            "User-Agent": "Mozilla/5.0"
        }, timeout=20)

        soup = BeautifulSoup(r.text, "html.parser")

        products = soup.select("a[href*='product']")

        new_found = False

        for p in products:
            link = p.get("href")
            if not link:
                continue

            if link not in seen_products:
                seen_products.add(link)
                full_link = "https://www.shein.in" + link
                send(f"🔥 SHEINVERSE RESTOCK / NEW ITEM\n{full_link}")
                new_found = True

        if not new_found:
            print("🔄 No new SHEINVERSE items")

    except Exception as e:
        print("⚠️ Error:", e)

    time.sleep(CHECK_INTERVAL)