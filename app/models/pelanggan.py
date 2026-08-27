from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, ForeignKey, func
from app.database import Base

class Pelanggan(Base):
    __tablename__ = "pelanggan"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    no_hp = Column(String(20), nullable=False)
    alamat = Column(Text)
    id_paket = Column(Integer, ForeignKey("paket_langganan.id"))
    status_langganan = Column(String(20), default="aktif")
    telegram_chat_id = Column(String(50), nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now())
    