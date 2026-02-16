from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.db import SessionLocal
from mysite.database.models import Product
from mysite.database.schema import (
    ProductInputSchema,
    ProductOutSchema
)

product_router = APIRouter(prefix="/products", tags=["Products"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@product_router.post("/", response_model=ProductOutSchema)
def create_product(product: ProductInputSchema, db: Session = Depends(get_db)):
    db_product = Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


@product_router.get("/", response_model=List[ProductOutSchema])
def list_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

@product_router.get("/{products_id}", response_model=ProductOutSchema)
def detail_products(products_id: int, db: Session = Depends(get_db)):
    products = db.query(Product).filter(Product.id == products_id).first()
    if not products:
        raise HTTPException(status_code=404, detail="products not found")
    return products


@product_router.put("/{products_id}/", response_model=dict)
async def update_products(products_id: int, products: ProductInputSchema,
                      db: Session = Depends(get_db)):
    products_db = db.query(Product).filter(Product.id == products_id).first()
    if not products_db:
        raise HTTPException(status_code=404, detail="products not found")
    for products_key, products_value in products.dict().items():
        setattr(products_db, products_key, products_value)

    db.commit()
    db.refresh(products_db)
    return {'message': 'products updated'}


@product_router.delete("/{products_id}/", response_model=dict)
async def delete_products(products_id: int, db: Session = Depends(get_db)):
    products_db = db.query(Product).filter(Product.id == products_id).first()
    if not products_db:
        raise HTTPException(status_code=404, detail="products not found")
    db.delete(products_db)
    db.commit()
    return {'message': 'products deleted'}