\# LJN Payment System — Backend



Backend API untuk Sistem Pembayaran WiFi Pelanggan berbasis web yang terintegrasi dengan payment gateway, dikembangkan sebagai bagian dari Kerja Praktik (KP) Program Studi Teknik Informatika, Institut Teknologi Sumatera (ITERA), di PT. Lintas Jaringan Nusantara (LJN MUBA).



\## Tentang Proyek



Sistem ini dibangun untuk menggantikan proses pencatatan pembayaran WiFi pelanggan yang sebelumnya dilakukan secara manual, dengan mengotomatisasi verifikasi dan pembaruan status transaksi melalui integrasi payment gateway (Midtrans Snap API).



\*\*Repository terkait:\*\* \[ljn-payment-frontend](#) \*(sesuaikan link jika sudah dibuat)\*



\## Tech Stack



\- \*\*Framework:\*\* FastAPI (Python)

\- \*\*Database:\*\* PostgreSQL + SQLAlchemy ORM

\- \*\*Autentikasi:\*\* JWT (python-jose) + bcrypt (passlib)

\- \*\*Payment Gateway:\*\* Midtrans Snap API (Sandbox)

\- \*\*HTTP Client:\*\* httpx



\## Fitur Utama



\- CRUD Pelanggan, Paket Langganan, dan Tagihan

\- Generate tagihan otomatis dengan nominal sesuai paket langganan pelanggan

\- Integrasi Midtrans Snap API — pembuatan transaksi, custom expiry duration

\- Webhook handler dengan \*\*signature verification\*\* dan \*\*idempotency\*\* (anti duplicate processing)

\- Endpoint regenerate transaksi untuk link pembayaran yang kedaluwarsa

\- Autentikasi admin berbasis JWT, seluruh endpoint CRUD terproteksi

\- Endpoint publik untuk pelanggan mengecek status tagihan (tanpa perlu login)



\## Struktur Proyek



```

backend/

├── app/

│   ├── main.py                 # Entry point FastAPI

│   ├── database.py             # Koneksi database (SQLAlchemy)

│   ├── models/                 # Model SQLAlchemy (tabel database)

│   ├── schemas/                # Schema Pydantic (request/response)

│   ├── routers/                # Endpoint API per modul

│   ├── services/                # Logic bisnis (payment gateway, auth)

│   └── dependencies/            # Dependency injection (proteksi JWT)

├── create\_admin.py             # Script CLI membuat akun admin pertama

├── .env.example                 # Contoh konfigurasi environment

└── requirements.txt

```



\## Instalasi \& Menjalankan Secara Lokal



\### 1. Clone Repository



```bash

git clone https://github.com/username-kamu/ljn-payment-backend.git

cd ljn-payment-backend

```



\### 2. Buat \& Aktifkan Virtual Environment



```

bash

python -m venv venv



\# Windows (Git Bash)

source venv/Scripts/activate



\# Windows (PowerShell/CMD)

venv\\Scripts\\activate

```



\### 3. Install Dependencies



```

bash

pip install -r requirements.txt

```



\### 4. Konfigurasi Environment



Salin `.env.example` menjadi `.env`, lalu sesuaikan nilainya:



```env

DATABASE\_URL=postgresql://username:password@localhost:5432/ljn\_payment

MIDTRANS\_SERVER\_KEY=your\_midtrans\_sandbox\_server\_key

MIDTRANS\_IS\_PRODUCTION=False

JWT\_SECRET\_KEY=your\_random\_secret\_key

JWT\_ALGORITHM=HS256

JWT\_EXPIRE\_MINUTES=1440

```



\### 5. Setup Database



Buat database PostgreSQL dengan nama `ljn\_payment`, lalu jalankan skema tabel (lihat `docs/schema.sql` atau buat tabel sesuai model di `app/models/`).



\### 6. Buat Akun Admin Pertama



```bash

python create\_admin.py

```



\### 7. Jalankan Server



```bash

uvicorn app.main:app --reload

```



Server berjalan di `http://127.0.0.1:8000`. Dokumentasi API interaktif (Swagger UI) tersedia di `http://127.0.0.1:8000/docs`.



\## Testing Payment Gateway (Webhook)



Karena Midtrans membutuhkan URL publik untuk mengirim notifikasi webhook, gunakan \[ngrok](https://ngrok.com) saat menguji alur pembayaran:



```bash

ngrok http 8000

```



Daftarkan URL forwarding ngrok (`https://xxxx.ngrok-free.dev/webhook/midtrans`) sebagai \*\*Payment Notification URL\*\* di Dashboard Midtrans Sandbox → Settings → Payment → URL Notifikasi.



\## Autentikasi



Seluruh endpoint CRUD (kecuali `/auth/login` dan `/webhook/\*`) memerlukan JWT token. Setelah login melalui `POST /auth/login`, sertakan token pada header setiap request:



```

Authorization: Bearer <access\_token>

```



\## Catatan Keamanan



\- File `.env` \*\*tidak\*\* disertakan dalam repository ini — gunakan `.env.example` sebagai referensi struktur konfigurasi.

\- Endpoint `POST /auth/register` diproteksi (hanya admin yang sudah login yang dapat menambahkan admin baru).

\- Signature verification diterapkan pada webhook Midtrans untuk memastikan notifikasi berasal dari sumber yang sah.



\## Lisensi



Proyek ini dikembangkan untuk keperluan akademik (Kerja Praktik) dan tidak dimaksudkan untuk penggunaan produksi tanpa penyesuaian lebih lanjut, khususnya terkait keamanan dan skalabilitas.



\---



\*\*Penulis:\*\* M. Gymnastiar Syahputra — 123140135

Program Studi Teknik Informatika, Institut Teknologi Sumatera (ITERA)

