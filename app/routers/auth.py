from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.admin import Admin
from app.schemas.auth import LoginRequest, LoginResponse, RegisterRequest, RegisterResponse
from app.services.auth import verify_password, create_access_token, hash_password
from app.dependencies.auth import get_current_admin

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.post("/login", response_model=LoginResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    admin = db.query(Admin).filter(Admin.email == data.email).first()
    if not admin or not verify_password(data.password, admin.password_hash):
        raise HTTPException(status_code=401, detail="Email atau password salah")

    token = create_access_token({"sub": str(admin.id), "email": admin.email})
    return LoginResponse(access_token=token, nama=admin.nama)


@router.post("/register", response_model=RegisterResponse, status_code=201)
def register(
    data: RegisterRequest,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)  # <-- proteksi ditambahkan
):
    existing = db.query(Admin).filter(Admin.email == data.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email sudah terdaftar")

    new_admin = Admin(
        email=data.email,
        password_hash=hash_password(data.password),
        nama=data.nama
    )
    db.add(new_admin)
    db.commit()
    db.refresh(new_admin)
    return new_admin