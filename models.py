from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base

class Item(Base):
    """
    SQLAlchemy Model: mendefinisikan struktur tabel 'items' di database.
    Fokus: Storage (penyimpanan data fisik di SQLite)
    """
    __tablename__ = "items"

    id          = Column(Integer, primary_key=True, index=True)
    name        = Column(String, index=True, nullable=False)
    description = Column(String, nullable=True)
    price       = Column(Float, nullable=False)
    is_available = Column(Boolean, default=True)
