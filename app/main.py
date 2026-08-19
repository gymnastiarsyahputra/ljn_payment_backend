from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.models import paket_langganan, pelanggan, tagihan, transaksi, webhook_log
from app.routers import pelanggan as pelanggan_router
from app.routers import paket_langganan as paket_router
from app.routers import tagihan as tagihan_router
from app.routers import transaksi as transaksi_router
from app.routers import webhook as webhook_router
from app.routers import auth as auth_router

app = FastAPI(title="LJN Payment System API")

# Tambahkan ini
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pelanggan_router.router)
app.include_router(paket_router.router)
app.include_router(tagihan_router.router)
app.include_router(transaksi_router.router)
app.include_router(webhook_router.router)
app.include_router(auth_router.router)

@app.get("/")
def read_root():
    return {"message": "LJN Payment System API is running"}