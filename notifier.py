import os
import requests
from dotenv import load_dotenv

load_dotenv()

telegram_token = os.getenv("TELEGRAM_TOKEN")
telegram_chat_id = os.getenv("TELEGRAM_CHAT_ID")
telegram_url = f"https://api.telegram.org/bot{telegram_token}/sendMessage"

def push(text: str):
    if not telegram_token or not telegram_chat_id:
        print("Telegram token or chat ID not found in environment variables.")
        return

    payload = {
        "chat_id": telegram_chat_id,
        "text": text
    }
    try:
        response = requests.post(telegram_url, json=payload)
        if response.status_code == 200:
            print(f"Notification sent: {text}")
        else:
            print(f"Failed to send notification: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Error sending notification: {e}")
