from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    nama: str


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    nama: str


class RegisterResponse(BaseModel):
    id: int
    email: str
    nama: str