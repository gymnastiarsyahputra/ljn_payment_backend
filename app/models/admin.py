from sqlalchemy import Column, Integer, String, TIMESTAMP, func
from app.database import Base

class Admin(Base):
    __tablename__ = "admin"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    nama = Column(String(100), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())