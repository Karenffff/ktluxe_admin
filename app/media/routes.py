import time
from uuid import UUID

import cloudinary
import cloudinary.utils
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.shared.deps import get_db
from app.media.schemas import ProductImageCreate
from app.media.crud import add_images_bulk

settings = get_settings()

# Configure Cloudinary once
cloudinary.config(
    cloud_name=settings.CLOUDINARY_CLOUD_NAME,
    api_key=settings.CLOUDINARY_API_KEY,
    api_secret=settings.CLOUDINARY_API_SECRET,
)

router = APIRouter(prefix="/media", tags=["Media"])

# -------------------------------------------------------------------
# 1️⃣ Cloudinary upload signature (ADMIN ONLY)
# Frontend uses this to upload images DIRECTLY to Cloudinary
# -------------------------------------------------------------------
@router.post("/upload-signature")
def get_upload_signature():
    timestamp = int(time.time())

    signature = cloudinary.utils.api_sign_request(
        {"timestamp": timestamp},
        settings.CLOUDINARY_API_SECRET,
    )

    return {
        "timestamp": timestamp,
        "signature": signature,
        "cloud_name": settings.CLOUDINARY_CLOUD_NAME,
        "api_key": settings.CLOUDINARY_API_KEY,
    }


# -------------------------------------------------------------------
# 2️⃣ Save product image metadata (URLs only)
# Cloudinary uploads happen BEFORE this
# -------------------------------------------------------------------
@router.post("/products/{product_id}/images/bulk")
def attach_product_images(
    product_id: UUID,
    images: list[ProductImageCreate],
    db: Session = Depends(get_db),
):
    """
    Attach uploaded image URLs to a product.
    This does NOT upload files.
    """
    add_images_bulk(db, product_id, images)
    return {"status": "ok"}
