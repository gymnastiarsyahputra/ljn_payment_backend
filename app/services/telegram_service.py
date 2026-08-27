import httpx
import os

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_API_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"


def kirim_pesan_telegram(chat_id: str, pesan: str):
    if not chat_id:
        return None
    try:
        with httpx.Client() as client:
            response = client.post(
                f"{TELEGRAM_API_URL}/sendMessage",
                json={
                    "chat_id": chat_id,
                    "text": pesan,
                    "parse_mode": "HTML"
                }
            )
            print(f"Telegram response: {response.status_code} - {response.text}")
            return response.json()
    except Exception as e:
        print(f"Gagal kirim pesan Telegram: {e}")
        return None