from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

# IMPORTANT: import models so they register with Base.metadata
from app.products.models import Product
from app.collections.models import Collection
from app.tags.models import Tag
from app.media.models import ProductImage
from app.variants.models import ProductVariant
from app.inventory.models import Inventory
