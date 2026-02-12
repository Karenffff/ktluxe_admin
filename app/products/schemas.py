from pydantic import BaseModel
from typing import List
from uuid import UUID
from datetime import datetime
from app.media.schemas import ProductImageOut



class ProductCreate(BaseModel):
    title: str
    description: str | None = None
    status: str = "draft"


class ProductUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None


class ProductOut(BaseModel):
    id: UUID
    title: str
    description: str | None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

class StoreVariantOut(BaseModel):
    id: UUID
    price: int
    attributes: dict
    quantity: int

    class Config:
        from_attributes = True

class StoreProductOut(BaseModel):
    id: UUID
    title: str
    description: str | None
    images: List[ProductImageOut]
    variants: List[StoreVariantOut]

    class Config:
        from_attributes = True

class PaginatedProducts(BaseModel):
    items: list[ProductListItem]
    total: int
    page: int
    page_size: int
    total_pages: int