from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.tagihan import Tagihan
from app.models.pelanggan import Pelanggan
from app.models.paket_langganan import PaketLangganan
from app.schemas.tagihan import TagihanCreate, TagihanResponse
from app.dependencies.auth import get_current_admin

router = APIRouter(
    prefix="/tagihan",
    tags=["Tagihan"]
)


@router.post("/", response_model=TagihanResponse, status_code=201)
def create_tagihan(
    tagihan: TagihanCreate,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    pelanggan = db.query(Pelanggan).filter(Pelanggan.id == tagihan.id_pelanggan).first()
    if not pelanggan:
        raise HTTPException(status_code=404, detail="Pelanggan tidak ditemukan")

    if not pelanggan.id_paket:
        raise HTTPException(status_code=400, detail="Pelanggan belum memiliki paket langganan")

    paket = db.query(PaketLangganan).filter(PaketLangganan.id == pelanggan.id_paket).first()
    if not paket:
        raise HTTPException(status_code=404, detail="Paket langganan tidak ditemukan")

    existing = db.query(Tagihan).filter(
        Tagihan.id_pelanggan == tagihan.id_pelanggan,
        Tagihan.periode_bulan == tagihan.periode_bulan,
        Tagihan.periode_tahun == tagihan.periode_tahun
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Tagihan untuk periode ini sudah ada")

    new_tagihan = Tagihan(
        id_pelanggan=tagihan.id_pelanggan,
        periode_bulan=tagihan.periode_bulan,
        periode_tahun=tagihan.periode_tahun,
        jumlah_tagihan=paket.harga_bulanan,
        tanggal_jatuh_tempo=tagihan.tanggal_jatuh_tempo,
        status="belum_bayar"
    )
    db.add(new_tagihan)
    db.commit()
    db.refresh(new_tagihan)
    return new_tagihan


@router.get("/", response_model=List[TagihanResponse])
def get_all_tagihan(
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    return db.query(Tagihan).all()


@router.get("/{tagihan_id}", response_model=TagihanResponse)
def get_tagihan(
    tagihan_id: int,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    tagihan = db.query(Tagihan).filter(Tagihan.id == tagihan_id).first()
    if not tagihan:
        raise HTTPException(status_code=404, detail="Tagihan tidak ditemukan")
    return tagihan