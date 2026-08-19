from pydantic import BaseModel
from datetime import datetime
from typing import Any

class WebhookLogCreate(BaseModel):
    order_id: str
    payload: Any  # payload mentah dari Midtrans/Xendit, bisa berbagai bentuk JSON

class WebhookLogResponse(WebhookLogCreate):
    id: int
    received_at: datetime

    class Config:
        from_attributes = True