import httpx
import base64
import os
import hashlib
from datetime import datetime, timedelta

MIDTRANS_SERVER_KEY = os.getenv("MIDTRANS_SERVER_KEY")
MIDTRANS_SNAP_URL = "https://app.sandbox.midtrans.com/snap/v1/transactions"

def get_auth_header():
    # Midtrans pakai Basic Auth: server_key di-encode base64
    auth_string = f"{MIDTRANS_SERVER_KEY}:"
    encoded = base64.b64encode(auth_string.encode()).decode()
    return {
        "Authorization": f"Basic {encoded}",
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

def create_snap_transaction(order_id: str, amount: float, tanggal_jatuh_tempo, nama_pelanggan: str, email_pelanggan: str):
    # Hitung durasi expiry dari sekarang sampai tanggal jatuh tempo
    now = datetime.now()
    jatuh_tempo_dt = datetime.combine(tanggal_jatuh_tempo, datetime.min.time())
    durasi_hari = max((jatuh_tempo_dt - now).days, 1)  # minimal 1 hari

    payload = {
        "transaction_details": {
            "order_id": order_id,
            "gross_amount": int(amount)
        },
        "customer_details": {
            "first_name": nama_pelanggan,
            "email": email_pelanggan
        },
        "expiry": {
            "unit": "days",
            "duration": durasi_hari
        }
    }

    with httpx.Client() as client:
        response = client.post(MIDTRANS_SNAP_URL, json=payload, headers=get_auth_header())
        response.raise_for_status()
        return response.json()

def verify_signature(order_id: str, status_code: str, gross_amount: str, signature_key: str) -> bool:
    raw_string = f"{order_id}{status_code}{gross_amount}{MIDTRANS_SERVER_KEY}"
    computed_signature = hashlib.sha512(raw_string.encode()).hexdigest()
    return computed_signature == signature_key