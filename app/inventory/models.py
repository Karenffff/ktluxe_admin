from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from uuid import uuid4
from app.db.base import Base

class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    variant_id = Column(UUID(as_uuid=True), ForeignKey("product_variants.id"), unique=True)

    quantity = Column(Integer, default=0)

    variant = relationship("ProductVariant", back_populates="inventory")
