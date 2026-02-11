from sqlalchemy import Column, String, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from uuid import uuid4
from app.db.base import Base
from app.db.association_tables import product_collections

class Collection(Base):
    __tablename__ = "collections"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    name = Column(String(255), nullable=False, unique=True)
    handle = Column(String(255), nullable=False, unique=True)
    sort_order = Column(Integer, default=0)

    products = relationship(
        "Product",
        secondary=product_collections,
        back_populates="collections"
    )
