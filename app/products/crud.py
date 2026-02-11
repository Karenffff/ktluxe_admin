from sqlalchemy.orm import Session
from app.products.models import Product
from app.products.schemas import ProductCreate, ProductUpdate


def create_product(db: Session, payload: ProductCreate) -> Product:
    product = Product(**payload.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def list_products(db: Session) -> list[Product]:
    return db.query(Product).order_by(Product.created_at.desc()).all()


def get_product(db: Session, product_id) -> Product | None:
    return db.query(Product).filter(Product.id == product_id).first()


def update_product(
    db: Session,
    product: Product,
    payload: ProductUpdate
) -> Product:
    for field, value in payload.dict(exclude_unset=True).items():
        setattr(product, field, value)
    db.commit()
    db.refresh(product)
    return product


def list_active_products(db: Session):
    return (
        db.query(Product)
        .filter(Product.status == "active")
        .order_by(Product.created_at.desc())
        .all()
    )


def get_active_product(db: Session, product_id):
    return (
        db.query(Product)
        .filter(
            Product.id == product_id,
            Product.status == "active"
        )
        .first()
    )