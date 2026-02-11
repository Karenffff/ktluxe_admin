from pydantic import BaseModel
from typing import Dict

class VariantCreate(BaseModel):
    sku: str
    price: int
    attributes: Dict[str, str]
    quantity: int = 0
