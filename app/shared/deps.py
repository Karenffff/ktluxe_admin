from typing import Generator
from sqlalchemy.orm import Session

from app.db.session import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    Database session dependency

    - Opens a new SQLAlchemy session per request
    - Commits only when explicitly told
    - Rolls back on exception
    - Closes session properly

    This is Shopify-level safe behavior.
    """
    db = SessionLocal()
    try:
        yield db
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
