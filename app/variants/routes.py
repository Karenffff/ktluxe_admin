from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import UUID
from app.shared.deps import get_db
from app.variants.schemas import VariantCreate
from app.variants.crud import create_variant

router = APIRouter(prefix="/products/{product_id}/variants")

@router.post("")
def create(
    product_id: UUID,
    payload: VariantCreate,
    db: Session = Depends(get_db),
):
    variant = create_variant(db, product_id, payload)
    return {
        "id": variant.id,
        "sku": variant.sku,
        "price": variant.price,
        "attributes": variant.attributes,
        "quantity": variant.inventory.quantity,
    }
