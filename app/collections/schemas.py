from pydantic import BaseModel
from uuid import UUID


class CollectionCreate(BaseModel):
    name: str
    handle: str


class CollectionOut(BaseModel):
    id: UUID
    name: str
    handle: str

    class Config:
        from_attributes = True
