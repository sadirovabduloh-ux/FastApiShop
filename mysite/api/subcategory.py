from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.db import SessionLocal
from mysite.database.models import SubCategory
from mysite.database.schema import (
    SubCategoryInputSchema,
    SubCategoryOutSchema
)

subcategory_router = APIRouter(prefix="/subcategories", tags=["SubCategories"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@subcategory_router.post("/", response_model=SubCategoryOutSchema)
def create_subcategory(
    subcategory: SubCategoryInputSchema,
    db: Session = Depends(get_db)
):
    db_sub = SubCategory(**subcategory.dict())
    db.add(db_sub)
    db.commit()
    db.refresh(db_sub)
    return db_sub


@subcategory_router.get("/", response_model=List[SubCategoryOutSchema])
def list_subcategories(db: Session = Depends(get_db)):
    return db.query(SubCategory).all()


@subcategory_router.get("/{subcategories_id}", response_model=SubCategoryOutSchema)
def detail_subcategories(subcategories_id: int, db: Session = Depends(get_db)):
    subcategories = db.query(SubCategory).filter(SubCategory.id == subcategories_id).first()
    if not subcategories:
        raise HTTPException(status_code=404, detail="subcategories not found")
    return subcategories


@subcategory_router.put("/{subcategories_id}/", response_model=dict)
async def update_subcategories(subcategories_id: int, subcategories: SubCategoryInputSchema,
                      db: Session = Depends(get_db)):
    subcategories_db = db.query(SubCategory).filter(SubCategory.id == subcategories_id).first()
    if not subcategories_db:
        raise HTTPException(status_code=404, detail="subcategories not found")
    for subcategories_key, subcategories_value in subcategories.dict().items():
        setattr(subcategories_db, subcategories_key, subcategories_value)

    db.commit()
    db.refresh(subcategories_db)
    return {'message': 'subcategories updated'}


@subcategory_router.delete("/{subcategories_id}/", response_model=dict)
async def delete_subcategories(subcategories_id: int, db: Session = Depends(get_db)):
    subcategories_db = db.query(SubCategory).filter(SubCategory.id == subcategories_id).first()
    if not subcategories_db:
        raise HTTPException(status_code=404, detail="subcategories not found")
    db.delete(subcategories_db)
    db.commit()
    return {'message': 'subcategories deleted'}