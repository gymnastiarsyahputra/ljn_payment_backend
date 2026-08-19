from sqlalchemy import Column, Integer, String, Numeric, TIMESTAMP, ForeignKey, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from app.database import Base

class Transaksi(Base):
    __tablename__ = "transaksi"

    id = Column(Integer, primary_key=True, index=True)
    id_tagihan = Column(Integer, ForeignKey("tagihan.id"), nullable=False)
    order_id = Column(String(100), unique=True, nullable=False)
    gateway_transaction_id = Column(String(100))
    metode_pembayaran = Column(String(30))
    jumlah_dibayar = Column(Numeric(10, 2), nullable=False)
    status_pembayaran = Column(String(20), default="pending")
    payment_url = Column(Text)
    waktu_expired = Column(TIMESTAMP)
    raw_response = Column(JSONB)
    waktu_transaksi = Column(TIMESTAMP, server_default=func.now())
    waktu_pembayaran = Column(TIMESTAMP)