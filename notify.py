import os, requests

def send(text):
    token = os.getenv("TELEGRAM_TOKEN")
    chat = os.getenv("TELEGRAM_CHAT_ID")
    if not token or not chat:
        print("TELEGRAM NOT CONFIGURED: variables missing in this terminal")
        print(text)
        return
    try:
        r = requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": chat, "text": text}, timeout=20)
        print("Telegram replied:", r.status_code, r.text[:200])
    except Exception as e:
        print("Telegram send FAILED:", type(e)._name_)