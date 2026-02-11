from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.shared.deps import get_db
from app.tags.schemas import TagCreate, TagOut
from app.tags.crud import create_tag, list_tags

router = APIRouter(prefix="/tags")


@router.post("", response_model=TagOut)
def create(payload: TagCreate, db: Session = Depends(get_db)):
    return create_tag(db, payload)


@router.get("", response_model=list[TagOut])
def list_all(db: Session = Depends(get_db)):
    return list_tags(db)
