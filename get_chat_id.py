import requests
import os
from dotenv import load_dotenv
import time

load_dotenv()

TOKEN = os.getenv("TELEGRAM_API_TOKEN")

if not TOKEN:
    print("Error: TELEGRAM_API_TOKEN not found in .env")
    exit(1)

def get_chat_id():
    url = f"https://api.telegram.org/bot{TOKEN}/getUpdates"
    print(f"Checking for messages on bot (Token: ...{TOKEN[-5:]})...")
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        if not data.get("ok"):
            print("Error response from Telegram:", data)
            return

        updates = data.get("result", [])
        if not updates:
            print("No new messages found.")
            print("Please open your bot in Telegram and send it a message (e.g. 'Hello').")
            print("Then run this script again.")
            return

        # Get latest message
        latest = updates[-1]
        chat = latest.get("message", {}).get("chat", {})
        chat_id = chat.get("id")
        username = chat.get("username")
        
        print("\nSUCCESS! Found Chat ID.")
        print("-" * 30)
        print(f"User: @{username}")
        print(f"Chat ID: {chat_id}")
        print("-" * 30)
        print("\nPlease add this to your .env file:")
        print(f"TELEGRAM_CHAT_ID={chat_id}")

    except Exception as e:
        print(f"Error fetching updates: {e}")

if __name__ == "__main__":
    get_chat_id()
