from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class PelangganBase(BaseModel):
    nama: str
    email: EmailStr
    no_hp: str
    alamat: Optional[str] = None
    id_paket: Optional[int] = None
    status_langganan: str = "aktif"
    telegram_chat_id: Optional[str] = None

class PelangganCreate(PelangganBase):
    pass

class PelangganUpdate(BaseModel):
    nama: Optional[str] = None
    email: Optional[EmailStr] = None
    no_hp: Optional[str] = None
    alamat: Optional[str] = None
    id_paket: Optional[int] = None
    status_langganan: Optional[str] = None
    telegram_chat_id: Optional[str] = None

class PelangganResponse(PelangganBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True