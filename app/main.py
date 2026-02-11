from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.db.session import engine
from app.db.base import Base

from app.products.routes import router as product_router
from app.media.routes import router as media_router
from app.variants.routes import router as variant_router
from app.tags.routes import router as tag_router
from app.collections.routes import router as collection_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Runs once on startup and once on shutdown
    Similar to Django ready() or Node app bootstrap
    """

    # 🔹 STARTUP
    print("🚀 KTLUXE Admin API starting...")

    # Temporary: create tables (later replace with Alembic)
    Base.metadata.create_all(bind=engine)

    yield  # ---- application runs here ----

    # 🔹 SHUTDOWN
    print("🛑 KTLUXE Admin API shutting down...")


app = FastAPI(
    title="KTLUXE Admin API",
    version="0.1.0",
    lifespan=lifespan
)

# ------------------------
# Middleware
# ------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",   # Next.js local
        "https://ktluxehair.com",  # production storefront
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------
# Routers
# ------------------------


app.include_router(product_router, prefix="/admin", tags=["Products"])
app.include_router(media_router, prefix="/admin", tags=["Images"])
app.include_router(variant_router, prefix="/admin", tags=["Variants"])
app.include_router(tag_router, prefix="/admin", tags=["Tags"])
app.include_router(collection_router, prefix="/admin", tags=["Collections"])
# ------------------------
# Health Check
# ------------------------

@app.get("/health")
def health_check():
    return {"status": "ok"}
