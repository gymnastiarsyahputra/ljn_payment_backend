from pydantic import BaseModel
from decimal import Decimal
from typing import Optional

# Schema dasar, dipakai bareng buat Create & Response
class PaketLanggananBase(BaseModel):
    nama_paket: str
    kecepatan: Optional[str] = None
    harga_bulanan: Decimal
    deskripsi: Optional[str] = None

class PaketLanggananUpdate(BaseModel):
    nama_paket: Optional[str] = None
    kecepatan: Optional[str] = None
    harga_bulanan: Optional[Decimal] = None
    deskripsi: Optional[str] = None
    
# Schema untuk request saat CREATE (POST)
class PaketLanggananCreate(PaketLanggananBase):
    pass

# Schema untuk response (yang dikirim balik ke client)
class PaketLanggananResponse(PaketLanggananBase):
    id: int

    class Config:
        from_attributes = True  # supaya bisa baca langsung dari SQLAlchemy model