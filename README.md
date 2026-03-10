# 📦 Tugas Individu — CRUD FastAPI + SQLAlchemy
**Pemrograman Web Lanjut | Pertemuan 3**  
Nama: *ANDI KHAERUNNISA ODDANG*  
NIM: *H071241068*

---

## 🗂️ Struktur Proyek

```
crud_fastapi/
├── main.py          # Endpoint API (routes)
├── models.py        # SQLAlchemy ORM Model (struktur tabel DB)
├── schemas.py       # Pydantic Schema (validasi input/output)
├── database.py      # Konfigurasi koneksi SQLite
├── requirements.txt # Daftar dependencies
└── README.md        # Panduan ini
```

---

## ⚙️ Cara Menjalankan

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Jalankan server
```bash
uvicorn main:app --reload
```

### 3. Buka Swagger UI
Buka browser dan akses:
```
http://127.0.0.1:8000/docs
```

---

## 📡 Daftar Endpoint

| Method | Endpoint               | Deskripsi                      | Status |
|--------|------------------------|--------------------------------|--------|
| GET    | `/api/v1/items/`       | Ambil semua item               | 200 OK |
| GET    | `/api/v1/items/{id}`   | Ambil item berdasarkan ID      | 200 OK |
| POST   | `/api/v1/items/`       | Tambah item baru               | 201 Created |
| PUT    | `/api/v1/items/{id}`   | Update seluruh data item       | 200 OK |
| DELETE | `/api/v1/items/{id}`   | Hapus item                     | 204 No Content |

---

## 🧱 Arsitektur & Konsep yang Diterapkan

### ORM (Object-Relational Mapping)
- **Model (`models.py`)** → Memetakan tabel `items` ke class Python `Item`
- Setiap kolom SQL direpresentasikan sebagai atribut class

### Pydantic Schema (`schemas.py`)
- `ItemCreate` → Validasi input saat membuat/update item
- `ItemResponse` → Format output JSON yang dikembalikan ke client
- `orm_mode = True` → Agar Pydantic bisa membaca objek SQLAlchemy langsung

### Dependency Injection (`get_db`)
- Membuka sesi database per request
- Menutup sesi otomatis setelah selesai (resource management)

### Best Practice URI
- Menggunakan kata benda plural: `/items/` bukan `/getItems/`
- Hierarki resource: `/items/{id}`
- Versi API: `/api/v1/items/`

---

## 🗄️ Database

Menggunakan **SQLite** (`items.db`) yang otomatis dibuat saat pertama kali dijalankan.  
Data awal (seed) otomatis ditambahkan berisi 4 contoh item.
