from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import List
import uuid

from app.database import get_db
from app.models.transaksi import Transaksi
from app.models.tagihan import Tagihan
from app.models.pelanggan import Pelanggan
from app.schemas.transaksi import TransaksiCreateResponse, TransaksiResponse
from app.services.payment_gateway import create_snap_transaction
from app.dependencies.auth import get_current_admin

router = APIRouter(
    prefix="/transaksi",
    tags=["Transaksi"]
)


@router.get("/tagihan/{id_tagihan}", response_model=List[TransaksiResponse])
def get_transaksi_by_tagihan(
    id_tagihan: int,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    return db.query(Transaksi).filter(Transaksi.id_tagihan == id_tagihan).all()


@router.get("/{transaksi_id}", response_model=TransaksiResponse)
def get_transaksi(
    transaksi_id: int,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    transaksi = db.query(Transaksi).filter(Transaksi.id == transaksi_id).first()
    if not transaksi:
        raise HTTPException(status_code=404, detail="Transaksi tidak ditemukan")
    return transaksi


@router.get("/", response_model=List[TransaksiResponse])
def get_all_transaksi(
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    return db.query(Transaksi).all()


@router.post("/regenerate/{id_tagihan}", response_model=TransaksiCreateResponse, status_code=201)
def regenerate_transaksi(
    id_tagihan: int,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    tagihan = db.query(Tagihan).filter(Tagihan.id == id_tagihan).first()
    if not tagihan:
        raise HTTPException(status_code=404, detail="Tagihan tidak ditemukan")

    if tagihan.status == "lunas":
        raise HTTPException(status_code=400, detail="Tagihan ini sudah lunas, tidak perlu transaksi baru")

    last_transaksi = db.query(Transaksi).filter(
        Transaksi.id_tagihan == id_tagihan
    ).order_by(Transaksi.waktu_transaksi.desc()).first()

    if last_transaksi and last_transaksi.status_pembayaran not in ["expired", "failed"]:
        raise HTTPException(
            status_code=400,
            detail=f"Transaksi terakhir masih berstatus '{last_transaksi.status_pembayaran}', regenerate hanya untuk transaksi yang expired/failed"
        )

    pelanggan = db.query(Pelanggan).filter(Pelanggan.id == tagihan.id_pelanggan).first()
    order_id = f"TAGIHAN-{tagihan.id}-{uuid.uuid4().hex[:8]}"

    try:
        gateway_response = create_snap_transaction(
            order_id=order_id,
            amount=float(tagihan.jumlah_tagihan),
            tanggal_jatuh_tempo=tagihan.tanggal_jatuh_tempo,
            nama_pelanggan=pelanggan.nama,
            email_pelanggan=pelanggan.email
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Gagal menghubungi payment gateway: {str(e)}")

    waktu_expired = datetime.now() + timedelta(
        days=max((datetime.combine(tagihan.tanggal_jatuh_tempo, datetime.min.time()) - datetime.now()).days, 1)
    )

    new_transaksi = Transaksi(
        id_tagihan=tagihan.id,
        order_id=order_id,
        jumlah_dibayar=tagihan.jumlah_tagihan,
        status_pembayaran="pending",
        payment_url=gateway_response.get("redirect_url"),
        waktu_expired=waktu_expired,
        raw_response=gateway_response
    )
    db.add(new_transaksi)
    db.commit()
    db.refresh(new_transaksi)
    return new_transaksi


@router.post("/{id_tagihan}", response_model=TransaksiCreateResponse, status_code=201)
def create_transaksi(
    id_tagihan: int,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    tagihan = db.query(Tagihan).filter(Tagihan.id == id_tagihan).first()
    if not tagihan:
        raise HTTPException(status_code=404, detail="Tagihan tidak ditemukan")

    if tagihan.status == "lunas":
        raise HTTPException(status_code=400, detail="Tagihan ini sudah lunas")

    pelanggan = db.query(Pelanggan).filter(Pelanggan.id == tagihan.id_pelanggan).first()
    order_id = f"TAGIHAN-{tagihan.id}-{uuid.uuid4().hex[:8]}"

    try:
        gateway_response = create_snap_transaction(
            order_id=order_id,
            amount=float(tagihan.jumlah_tagihan),
            tanggal_jatuh_tempo=tagihan.tanggal_jatuh_tempo,
            nama_pelanggan=pelanggan.nama,
            email_pelanggan=pelanggan.email
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Gagal menghubungi payment gateway: {str(e)}")

    waktu_expired = datetime.now() + timedelta(
        days=max((datetime.combine(tagihan.tanggal_jatuh_tempo, datetime.min.time()) - datetime.now()).days, 1)
    )

    new_transaksi = Transaksi(
        id_tagihan=tagihan.id,
        order_id=order_id,
        jumlah_dibayar=tagihan.jumlah_tagihan,
        status_pembayaran="pending",
        payment_url=gateway_response.get("redirect_url"),
        waktu_expired=waktu_expired,
        raw_response=gateway_response
    )
    db.add(new_transaksi)
    db.commit()
    db.refresh(new_transaksi)
    return new_transaksi