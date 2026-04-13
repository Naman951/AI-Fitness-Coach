import requests
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def send_notification(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    
    data = {
        "chat_id": CHAT_ID,
        "text": message
    }

    requests.post(url, data=data)

import time
import schedule

def morning_reminder():
    send_notification("🌅 Good Morning!\nTime to eat your healthy breakfast 💪")

def lunch_reminder():
    send_notification("🍛 Lunch time! Don't skip your calories!")

def dinner_reminder():
    send_notification("🌙 Dinner time! Stay consistent 💯")

def water_reminder():
    send_notification("💧 Drink water!")

# Schedule (original same)
schedule.every().day.at("08:00").do(morning_reminder)
schedule.every().day.at("13:00").do(lunch_reminder)
schedule.every().day.at("20:00").do(dinner_reminder)
schedule.every(2).hours.do(water_reminder)

#  TESTING 
# schedule.every(10).seconds.do(lambda: send_notification("✅ Test message - bot working!"))

def run_scheduler():
    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    print("Scheduler started...")
    run_scheduler()