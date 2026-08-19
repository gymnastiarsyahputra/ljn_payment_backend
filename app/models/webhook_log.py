from sqlalchemy import Column, Integer, String, TIMESTAMP, func
from sqlalchemy.dialects.postgresql import JSONB
from app.database import Base

class WebhookLog(Base):
    __tablename__ = "webhook_log"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(String(100))
    payload = Column(JSONB, nullable=False)
    received_at = Column(TIMESTAMP, server_default=func.now())