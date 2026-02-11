from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.shared.deps import get_db
from app.collections.schemas import CollectionCreate, CollectionOut
from app.collections.crud import create_collection, list_collections

router = APIRouter(prefix="/collections")


@router.post("", response_model=CollectionOut)
def create(payload: CollectionCreate, db: Session = Depends(get_db)):
    return create_collection(db, payload)


@router.get("", response_model=list[CollectionOut])
def list_all(db: Session = Depends(get_db)):
    return list_collections(db)
