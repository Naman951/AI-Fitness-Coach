import requests
import os
from dotenv import load_dotenv
import time
import schedule
import datetime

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

# 🏋️ Workout Plan (day-wise)
def get_workout_plan():
    day = datetime.datetime.now().strftime("%A")

    plans = {
        "Monday": "🏋️ Chest Press + Bicep Curls + Tricep Dips",
        "Tuesday": "💪 Shoulder Press + Lateral Raises + Plank",
        "Wednesday": "😴 Rest Day",
        "Thursday": "🦵 Squats + Lunges + Leg Press",
        "Friday": "🔥 Deadlifts + Arms",
        "Saturday": "😴 Rest Day",
        "Sunday": "😴 Rest Day"
    }

    return plans.get(day, "Rest Day")

# 🍽️ Diet Plan (same daily)
def get_diet_plan():
    return (
        "🍽️ Diet Plan:\n"
        "• Breakfast: Oats + Banana + Milk\n"
        "• Lunch: Brown rice + Chicken + Veggies\n"
        "• Snack: Fruits + Nuts\n"
        "• Dinner: Grilled Fish + Quinoa\n"
    )

# 🌅 Morning → Full Plan
def morning_reminder():
    workout = get_workout_plan()
    diet = get_diet_plan()

    message = (
        "🌅 Good Morning!\n\n"
        f"{workout}\n\n"
        f"{diet}\n"
        "🔥 Believe in yourself, and your body will amaze you!"
    )

    send_notification(message)

# 🍛 Lunch
def lunch_reminder():
    send_notification("🍛 Lunch time! Brown rice + chicken lena mat bhoolna 💪")

# 🌙 Dinner
def dinner_reminder():
    send_notification("🌙 Dinner time! Light aur protein-rich meal lo 💯")

# 💧 Water
def water_reminder():
    send_notification("💧 Drink water! Stay hydrated!")

# ⏰ Schedule
schedule.every().day.at("08:00").do(morning_reminder)
schedule.every().day.at("13:45").do(lunch_reminder)
schedule.every().day.at("20:00").do(dinner_reminder)
schedule.every(2).hours.do(water_reminder)

# 🔁 Run loop
def run_scheduler():
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    print("Scheduler started...")
    run_scheduler()