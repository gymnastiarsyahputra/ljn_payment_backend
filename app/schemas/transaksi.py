from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime
from typing import Optional, Any

class TransaksiBase(BaseModel):
    id_tagihan: int
    order_id: str
    gateway_transaction_id: Optional[str] = None
    metode_pembayaran: Optional[str] = None
    jumlah_dibayar: Decimal
    status_pembayaran: str = "pending"
    payment_url: Optional[str] = None   
    waktu_expired: Optional[datetime] = None

class TransaksiCreate(BaseModel):
    id_tagihan: int
    # order_id, payment_url, dll di-generate otomatis oleh sistem (bukan input manual dari client)

class TransaksiResponse(TransaksiBase):
    id: int
    raw_response: Optional[Any] = None
    waktu_transaksi: datetime
    waktu_pembayaran: Optional[datetime] = None

    class Config:
        from_attributes = True
        
class TransaksiCreateResponse(BaseModel):
    id: int
    order_id: str
    payment_url: str
    jumlah_dibayar: Decimal
    waktu_expired: Optional[datetime] = None

    class Config:
        from_attributes = True