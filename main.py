from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Items API",
    description="RESTful API sederhana untuk manajemen Item menggunakan FastAPI + SQLAlchemy (ORM) + SQLite",
    version="1.0.0"
)


def get_db():
    """
    Mengelola siklus hidup koneksi database per request:
    1. Membuka sesi database
    2. Menyisipkan sesi ke dalam route FastAPI
    3. Menutup sesi otomatis setelah request selesai
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.on_event("startup")
def seed_data():
    """Mengisi database dengan data awal jika masih kosong."""
    db = SessionLocal()
    if db.query(models.Item).count() == 0:
        sample_items = [
            models.Item(name="Laptop Asus",     description="Laptop 15 inch RAM 16GB", price=8500000, is_available=True),
            models.Item(name="Mouse Logitech",  description="Mouse wireless ergonomis", price=350000,  is_available=True),
            models.Item(name="Keyboard Mechanical", description="Switch blue, TKL layout", price=750000, is_available=False),
            models.Item(name="Monitor LG 24\"", description="IPS panel 144Hz",           price=3200000, is_available=True),
        ]
        db.add_all(sample_items)
        db.commit()
    db.close()



@app.get("/", tags=["Root"])
def root():
    return {"message": "Selamat datang di Items API!", "docs": "/docs"}


@app.get("/api/v1/items/", response_model=List[schemas.ItemResponse], tags=["Items"])
def get_all_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Mengambil daftar semua item dari database.
    - **skip**: jumlah item yang dilewati (untuk pagination)
    - **limit**: jumlah maksimal item yang dikembalikan
    """
    items = db.query(models.Item).offset(skip).limit(limit).all()
    return items

@app.get("/api/v1/items/{item_id}", response_model=schemas.ItemResponse, tags=["Items"])
def get_item_by_id(item_id: int, db: Session = Depends(get_db)):
    """
    Mengambil satu item berdasarkan ID.
    Mengembalikan **404 Not Found** jika item tidak ditemukan.
    """
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail=f"Item dengan ID {item_id} tidak ditemukan")
    return item

@app.post("/api/v1/items/", response_model=schemas.ItemResponse, status_code=201, tags=["Items"])
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    """
    Membuat item baru dan menyimpannya ke database.
    Mengembalikan status **201 Created** jika berhasil.
    """
    db_item = models.Item(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


@app.put("/api/v1/items/{item_id}", response_model=schemas.ItemResponse, tags=["Items"])
def update_item(item_id: int, item: schemas.ItemCreate, db: Session = Depends(get_db)):
    """
    Mengganti seluruh data item (full update).
    Mengembalikan **404 Not Found** jika item tidak ditemukan.
    """
    db_item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail=f"Item dengan ID {item_id} tidak ditemukan")
    for key, value in item.dict().items():
        setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.delete("/api/v1/items/{item_id}", status_code=204, tags=["Items"])
def delete_item(item_id: int, db: Session = Depends(get_db)):
    """
    Menghapus item dari database.
    Mengembalikan **204 No Content** jika berhasil.
    """
    db_item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail=f"Item dengan ID {item_id} tidak ditemukan")
    db.delete(db_item)
    db.commit()
    return None
