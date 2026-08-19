from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.pelanggan import Pelanggan
from app.schemas.pelanggan import PelangganCreate, PelangganResponse, PelangganUpdate
from app.dependencies.auth import get_current_admin

router = APIRouter(
    prefix="/pelanggan",
    tags=["Pelanggan"]
)


@router.post("/", response_model=PelangganResponse, status_code=201)
def create_pelanggan(
    pelanggan: PelangganCreate,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    new_pelanggan = Pelanggan(**pelanggan.model_dump())
    db.add(new_pelanggan)
    db.commit()
    db.refresh(new_pelanggan)
    return new_pelanggan


@router.get("/", response_model=List[PelangganResponse])
def get_all_pelanggan(
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    return db.query(Pelanggan).all()


@router.get("/{pelanggan_id}", response_model=PelangganResponse)
def get_pelanggan(
    pelanggan_id: int,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    pelanggan = db.query(Pelanggan).filter(Pelanggan.id == pelanggan_id).first()
    if not pelanggan:
        raise HTTPException(status_code=404, detail="Pelanggan tidak ditemukan")
    return pelanggan


@router.put("/{pelanggan_id}", response_model=PelangganResponse)
def update_pelanggan(
    pelanggan_id: int,
    data: PelangganUpdate,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    pelanggan = db.query(Pelanggan).filter(Pelanggan.id == pelanggan_id).first()
    if not pelanggan:
        raise HTTPException(status_code=404, detail="Pelanggan tidak ditemukan")

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(pelanggan, key, value)

    db.commit()
    db.refresh(pelanggan)
    return pelanggan