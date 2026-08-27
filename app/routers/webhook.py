from fastapi import APIRouter, Depends, Request, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.models.transaksi import Transaksi
from app.models.tagihan import Tagihan
from app.models.webhook_log import WebhookLog
from app.services.payment_gateway import verify_signature
from app.models.pelanggan import Pelanggan
from app.services.telegram_service import kirim_pesan_telegram

router = APIRouter(
    prefix="/webhook",
    tags=["Webhook"]
)

@router.post("/midtrans")
async def midtrans_webhook(request: Request, db: Session = Depends(get_db)):
    payload = await request.json()

    order_id = payload.get("order_id")
    status_code = payload.get("status_code")
    gross_amount = payload.get("gross_amount")
    signature_key = payload.get("signature_key")
    transaction_status = payload.get("transaction_status")
    payment_type = payload.get("payment_type")
    fraud_status = payload.get("fraud_status")

    # 0. Verifikasi signature — TOLAK kalau tidak valid
    if not verify_signature(order_id, status_code, gross_amount, signature_key):
        raise HTTPException(status_code=403, detail="Signature tidak valid")

    # 1. Simpan log webhook mentah (untuk audit, apapun isinya)
    log = WebhookLog(order_id=order_id, payload=payload)
    db.add(log)
    db.commit()

    # 2. Cari transaksi terkait
    transaksi = db.query(Transaksi).filter(Transaksi.order_id == order_id).first()
    if not transaksi:
        # Tetap return 200 supaya Midtrans ga retry terus,
        # tapi log sudah tersimpan untuk investigasi manual
        return {"status": "ignored", "message": "Transaksi tidak ditemukan"}

    # 3. Idempotency check — kalau status sudah final, jangan diproses ulang
    if transaksi.status_pembayaran in ["success", "failed", "expired"]:
        return {"status": "ignored", "message": "Transaksi sudah dalam status final"}

    # 4. Mapping status Midtrans -> status internal kita
    if transaction_status == "settlement" or (transaction_status == "capture" and fraud_status == "accept"):
        new_status = "success"
    elif transaction_status in ["deny", "cancel"]:
        new_status = "failed"
    elif transaction_status == "expire":
        new_status = "expired"
    elif transaction_status == "pending":
        new_status = "pending"
    else:
        new_status = transaksi.status_pembayaran  # ga dikenali, biarkan seperti semula

    # 5. Update transaksi
    transaksi.status_pembayaran = new_status
    transaksi.metode_pembayaran = payment_type
    transaksi.gateway_transaction_id = payload.get("transaction_id")
    if new_status == "success":
        transaksi.waktu_pembayaran = datetime.now()

    # 6. Kalau sukses, update juga status tagihan jadi lunas
    if new_status == "success":
        tagihan = db.query(Tagihan).filter(Tagihan.id == transaksi.id_tagihan).first()
        if tagihan:
            tagihan.status = "lunas"


            pelanggan = db.query(Pelanggan).filter(Pelanggan.id == tagihan.id_pelanggan).first()
            if pelanggan and pelanggan.telegram_chat_id:
                pesan = (
                    f"✅ <b>Pembayaran Berhasil</b>\n\n"
                    f"Halo {pelanggan.nama},\n"
                    f"Pembayaran WiFi Anda periode {tagihan.periode_bulan}/{tagihan.periode_tahun} "
                    f"sebesar Rp{int(transaksi.jumlah_dibayar):,} telah kami terima.\n\n"
                    f"Terima kasih telah menggunakan layanan LJN MUBA."
                )
                kirim_pesan_telegram(pelanggan.telegram_chat_id, pesan)

    db.commit()

    return {"status": "ok", "message": f"Transaksi {order_id} diupdate ke {new_status}"}