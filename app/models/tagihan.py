from sqlalchemy import Column, Integer, String, Numeric, Date, TIMESTAMP, ForeignKey, func
from app.database import Base

class Tagihan(Base):
    __tablename__ = "tagihan"

    id = Column(Integer, primary_key=True, index=True)
    id_pelanggan = Column(Integer, ForeignKey("pelanggan.id"), nullable=False)
    periode_bulan = Column(Integer, nullable=False)
    periode_tahun = Column(Integer, nullable=False)
    jumlah_tagihan = Column(Numeric(10, 2), nullable=False)
    tanggal_jatuh_tempo = Column(Date, nullable=False)
    status = Column(String(20), default="belum_bayar")
    tanggal_generate = Column(TIMESTAMP, server_default=func.now())
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())