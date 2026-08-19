from pydantic import BaseModel
from decimal import Decimal
from datetime import date, datetime
from typing import Optional

class TagihanBase(BaseModel):
    id_pelanggan: int
    periode_bulan: int
    periode_tahun: int
    jumlah_tagihan: Decimal
    tanggal_jatuh_tempo: date
    status: str = "belum_bayar"

class TagihanCreate(BaseModel):
    id_pelanggan: int
    periode_bulan: int
    periode_tahun: int
    tanggal_jatuh_tempo: date
    # jumlah_tagihan TIDAK perlu diinput manual, nanti diambil otomatis dari harga paket pelanggan

class TagihanResponse(TagihanBase):
    id: int
    tanggal_generate: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True