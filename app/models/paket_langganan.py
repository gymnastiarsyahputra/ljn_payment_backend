from sqlalchemy import Column, Integer, String, Numeric, Text
from app.database import Base

class PaketLangganan(Base):
    __tablename__ = "paket_langganan"

    id = Column(Integer, primary_key=True, index=True)
    nama_paket = Column(String(50), nullable=False)
    kecepatan = Column(String(20))
    harga_bulanan = Column(Numeric(10, 2), nullable=False)
    deskripsi = Column(Text)