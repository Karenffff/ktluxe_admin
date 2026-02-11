from sqlalchemy.orm import Session
from app.collections.models import Collection
from app.collections.schemas import CollectionCreate


def create_collection(db: Session, payload: CollectionCreate) -> Collection:
    collection = Collection(**payload.model_dump())
    db.add(collection)
    db.commit()
    db.refresh(collection)
    return collection


def list_collections(db: Session) -> list[Collection]:
    return db.query(Collection).order_by(Collection.sort_order).all()
