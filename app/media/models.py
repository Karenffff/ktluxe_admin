from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from uuid import uuid4
from app.db.base import Base

class ProductImage(Base):
    __tablename__ = "product_images"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"))

    url = Column(String, nullable=False)
    alt_text = Column(String)
    position = Column(Integer, default=0)
    type = Column(String(20), default="gallery")

    product = relationship("Product", back_populates="images")
