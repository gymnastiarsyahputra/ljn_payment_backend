from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.paket_langganan import PaketLangganan
from app.schemas.paket_langganan import PaketLanggananCreate, PaketLanggananResponse, PaketLanggananUpdate
from app.dependencies.auth import get_current_admin

router = APIRouter(
    prefix="/paket",
    tags=["Paket Langganan"]
)

@router.post("/", response_model=PaketLanggananResponse, status_code=201)
def create_paket(
    paket: PaketLanggananCreate,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    new_paket = PaketLangganan(**paket.model_dump())
    db.add(new_paket)
    db.commit()
    db.refresh(new_paket)
    return new_paket


@router.get("/", response_model=List[PaketLanggananResponse])
def get_all_paket(
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    return db.query(PaketLangganan).all()


@router.get("/{paket_id}", response_model=PaketLanggananResponse)
def get_paket(
    paket_id: int,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    paket = db.query(PaketLangganan).filter(PaketLangganan.id == paket_id).first()
    if not paket:
        raise HTTPException(status_code=404, detail="Paket tidak ditemukan")
    return paket


@router.put("/{paket_id}", response_model=PaketLanggananResponse)
def update_paket(
    paket_id: int,
    data: PaketLanggananUpdate,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    paket = db.query(PaketLangganan).filter(PaketLangganan.id == paket_id).first()
    if not paket:
        raise HTTPException(status_code=404, detail="Paket tidak ditemukan")

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(paket, key, value)

    db.commit()
    db.refresh(paket)
    return paket