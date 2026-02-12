from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID

from app.shared.deps import get_db
from app.products.schemas import ProductCreate, ProductUpdate, ProductOut,StoreProductOut,PaginatedProducts
from app.products.crud import (
    create_product,
    list_products,
    get_product,
    update_product,   
    list_active_products,
    get_active_product,
)

router = APIRouter(prefix="/products")


@router.post("", response_model=ProductOut)
def create(payload: ProductCreate, db: Session = Depends(get_db)):
    return create_product(db, payload)


@router.get("", response_model=PaginatedProducts)
def list_all(db: Session = Depends(get_db)):
    return list_products(db)


@router.get("/{product_id}", response_model=ProductOut)
def retrieve(product_id: UUID, db: Session = Depends(get_db)):
    product = get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.put("/{product_id}", response_model=ProductOut)
def update(
    product_id: UUID,
    payload: ProductUpdate,
    db: Session = Depends(get_db)
):
    product = get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return update_product(db, product, payload)


@router.get("/store", response_model=list[ProductOut])
def store_list(db: Session = Depends(get_db)):
    return list_active_products(db)


@router.get("/store/{product_id}", response_model=StoreProductOut)
def store_detail(product_id: UUID, db: Session = Depends(get_db)):
    product = get_active_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product