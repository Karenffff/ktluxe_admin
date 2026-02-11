"""
Temporary DB initializer.

This is used only during early development.
Later, replace with Alembic migrations.
"""

from app.db.session import engine
from app.db.base import Base

# Import models so they register with Base
from app.products.models import Product
from app.inventory.models import Inventory


def init_db() -> None:
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("✅ Database tables created")
