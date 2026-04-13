# 🏋️ AI Fitness Coach

A clean and beginner-friendly AI fitness assistant built using **Streamlit, LangChain, and Groq**.
This project helps users with **healthy weight gain**, offering simple diet tips, workout guidance, and daily motivation.

It also includes a **Telegram reminder system** to keep users consistent with meals and hydration.

---

## ✨ Features

* 💬 Chat-based AI fitness coach (Streamlit UI)
* 🍛 Personalized weight gain guidance (Indian-friendly diet)
* 🏋️ Beginner workout suggestions
* ⚡ Fast responses using Groq via LangChain
* 🔔 Telegram reminders for meals & water

---

## 📁 Project Structure

```
.
├── app.py                   # Streamlit web app
├── llm.py                   # Terminal-based chat version
├── llm_helper.py            # Groq LLM setup
├── notifier.py              # Telegram reminder scheduler
├── prompt.txt               # Extended prompt (optional use)
├── requirements.txt         # Dependencies
├── .env                     # Telegram secrets (private)
└── .streamlit/secrets.toml  # Groq API key (private)
```

---

## 🛠 Tech Stack

* Python
* Streamlit
* LangChain
* Groq API
* Requests
* Schedule

---

## 🚀 Setup Guide

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd Rag-part2
```

### 2. Create Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Configuration

### ➤ Groq API Key (Streamlit)

Create file: `.streamlit/secrets.toml`

```toml
GROQ_API_KEY = "your_groq_api_key"
```

---

### ➤ Telegram Bot Setup

Create file: `.env`

```env
TELEGRAM_TOKEN=your_telegram_bot_token
CHAT_ID=your_chat_id
```

⚠️ **Important:**
These files are private and should **never be shared or pushed to GitHub**.

---

## ▶️ How to Run

### Run Web App (Recommended)

```bash
streamlit run app.py
```

---

### Run Terminal Version

```bash
python llm.py
```

---

### Start Telegram Reminders

```bash
python notifier.py
```

⏰ Default schedule:

* Breakfast → 08:00
* Lunch → 13:00
* Dinner → 20:00
* Water → Every 2 hours

---

## ⚙️ How It Works

* `app.py` → Streamlit chat interface
* `llm_helper.py` → connects to Groq model
* `llm.py` → terminal-based interaction
* `notifier.py` → sends scheduled Telegram messages

The assistant uses a structured prompt to generate **short, practical fitness advice**.

---

## 🧠 Future Improvements

* User profile input (age, weight, goals)
* Persistent chat history
* BMI & calorie calculator
* Custom reminder timing
* Direct integration of `prompt.txt`

---

## 📌 Notes

* Designed for **learning and beginner projects**
* Focused on **healthy weight gain**
* Uses **simple, practical recommendations**

---

## 📜 License

This project is free to use for learning and personal use.
You can add your own license if you plan to distribute it.

---

## ✅ Final Note

This README does **not include any API keys or sensitive data**.
Make sure to keep your `.env` and `secrets.toml` files secure.
