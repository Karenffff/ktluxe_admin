from sqlalchemy.orm import Session
from app.variants.models import ProductVariant
from app.inventory.models import Inventory

def create_variant(db: Session, product_id, payload):
    variant = ProductVariant(
        product_id=product_id,
        sku=payload.sku,
        price=payload.price,
        attributes=payload.attributes,
    )
    db.add(variant)
    db.flush()

    inventory = Inventory(
        variant_id=variant.id,
        quantity=payload.quantity,
    )
    db.add(inventory)

    db.commit()
    return variant
