from sqlalchemy.orm import Session
from app.products.models import Product
from app.products.schemas import ProductCreate, ProductUpdate


def create_product(db: Session, payload: ProductCreate) -> Product:
    product = Product(**payload.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def list_products(
    db: Session,
    page: int = 1,
    page_size: int = 10,
    search: str | None = None,
    status: str | None = None,
    sort_by: str = "created_at",
    sort_order: str = "desc",
):
    query = db.query(Product)

    # Filtering
    if status:
        query = query.filter(Product.status == status)

    if search:
        query = query.filter(Product.title.ilike(f"%{search}%"))

    # Sorting
    sort_column = getattr(Product, sort_by, Product.created_at)
    if sort_order == "asc":
        query = query.order_by(asc(sort_column))
    else:
        query = query.order_by(desc(sort_column))

    total = query.count()

    offset = (page - 1) * page_size
    items = query.offset(offset).limit(page_size).all()

    total_pages = (total + page_size - 1) // page_size

    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages,
    }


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