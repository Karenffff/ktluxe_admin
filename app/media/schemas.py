from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class ProductImageCreate(BaseModel):
    url: str
    alt_text: str | None = None
    position: int = 0
    type: str = "gallery"


class ProductImageOut(BaseModel):
    id: UUID
    product_id: UUID
    url: str
    alt_text: str | None = None
    position: int
    type: str
    created_at: datetime

    class Config:
        from_attributes = True