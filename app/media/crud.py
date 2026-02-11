from sqlalchemy.orm import Session
from app.media.models import ProductImage
from app.media.schemas import ProductImageCreate

def add_images_bulk(
    db: Session,
    product_id,
    images: list[ProductImageCreate],
):
    records = [
        ProductImage(
            product_id=product_id,
            **image.model_dump()
        )
        for image in images
    ]
    db.add_all(records)
    db.commit()
    return records
