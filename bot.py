import requests
import time

BOT_TOKEN = "8771069220:AAGWtUiYNNCl62_G6hccUdWtPO0q3jIhcwU"
CHAT_ID = "5523976168"

BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

def send_message(text):
    url = f"{BASE_URL}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "Markdown"
    }
    requests.post(url, data=payload)

def send_signal(pair, direction, entry, sl, tp1, tp2, tp3):
    message = f"""
🚨 *TRADE SIGNAL*

Pair: *{pair}*  
Type: *{direction}*

Entry: `{entry}`  
Stop Loss: `{sl}`  

🎯 Take Profit:
TP1: `{tp1}`
TP2: `{tp2}`
TP3: `{tp3}`

⚡ Trade Smart. Manage Risk.
"""
    send_message(message)

def main():
    print("Bot is running...")

    while True:
        command = input("Enter command: ")

        if command == "signal":
            pair = input("Pair: ")
            direction = input("LONG/SHORT: ")
            entry = input("Entry: ")
            sl = input("Stop Loss: ")
            tp1 = input("TP1: ")
            tp2 = input("TP2: ")
            tp3 = input("TP3: ")

            send_signal(pair, direction, entry, sl, tp1, tp2, tp3)

        elif command == "message":
            text = input("Message: ")
            send_message(text)

        elif command == "exit":
            break

        time.sleep(1)

if __name__ == "__main__":
    main()
