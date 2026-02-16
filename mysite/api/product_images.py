from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.db import SessionLocal
from mysite.database.models import ProductImage
from mysite.database.schema import (
    ProductImageInputSchema,
    ProductImageOutSchema
)

image_router = APIRouter(prefix="/product-images", tags=["Product Images"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@image_router.post("/", response_model=ProductImageOutSchema)
def create_image(image: ProductImageInputSchema, db: Session = Depends(get_db)):
    db_image = ProductImage(**image.dict())
    db.add(db_image)
    db.commit()
    db.refresh(db_image)
    return db_image


@image_router.get("/", response_model=List[ProductImageOutSchema])
def list_images(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()


@image_router.get("/{images_id}", response_model=ProductImageOutSchema)
def detail_images(images_id: int, db: Session = Depends(get_db)):
    images = db.query(ProductImage).filter(ProductImage.id == images_id).first()
    if not images:
        raise HTTPException(status_code=404, detail="images not found")
    return images


@image_router.put("/{images_id}/", response_model=dict)
async def update_images(images_id: int, images: ProductImageInputSchema,
                      db: Session = Depends(get_db)):
    images_db = db.query(ProductImage).filter(ProductImage.id == images_id).first()
    if not images_db:
        raise HTTPException(status_code=404, detail="images not found")
    for images_key, images_value in images.dict().items():
        setattr(images_db, images_key, images_value)

    db.commit()
    db.refresh(images_db)
    return {'message': 'images updated'}


@image_router.delete("/{images_id}/", response_model=dict)
async def delete_images(images_id: int, db: Session = Depends(get_db)):
    images_db = db.query(ProductImage).filter(ProductImage.id == images_id).first()
    if not images_db:
        raise HTTPException(status_code=404, detail="images not found")
    db.delete(images_db)
    db.commit()
    return {'message': 'images deleted'}