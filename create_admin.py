from app.database import SessionLocal
from app.models.admin import Admin
from app.services.auth import hash_password

def create_admin():
    db = SessionLocal()

    email = input("Email admin: ")
    password = input("Password admin: ")
    nama = input("Nama admin: ")

    existing = db.query(Admin).filter(Admin.email == email).first()
    if existing:
        print("Email sudah terdaftar!")
        return

    admin = Admin(
        email=email,
        password_hash=hash_password(password),
        nama=nama
    )
    db.add(admin)
    db.commit()
    print(f"Admin '{nama}' berhasil dibuat!")

if __name__ == "__main__":
    create_admin()