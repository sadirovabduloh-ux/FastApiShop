from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.db import SessionLocal
from mysite.database.models import Category
from mysite.database.schema import CategoryInputSchema, CategoryOutSchema

category_router = APIRouter(prefix="/categories", tags=["Categories"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@category_router.post("/", response_model=CategoryOutSchema)
def create_category(category: CategoryInputSchema, db: Session = Depends(get_db)):
    db_category = Category(**category.dict())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category


@category_router.get("/", response_model=List[CategoryOutSchema])
def list_categories(db: Session = Depends(get_db)):
    return db.query(Category).all()


@category_router.get("/{category_id}", response_model=CategoryOutSchema)
def detail_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="category not found")
    return category


@category_router.put("/{category_id}/", response_model=dict)
async def update_category(category_id: int, category: CategoryInputSchema,
                      db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if not category_db:
        raise HTTPException(status_code=404, detail="category not found")
    for category_key, category_value in category.dict().items():
        setattr(category_db, category_key, category_value)

    db.commit()
    db.refresh(category_db)
    return {'message': 'category updated'}


@category_router.delete("/{category_id}/", response_model=dict)
async def delete_category(category_id: int, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if not category_db:
        raise HTTPException(status_code=404, detail="category not found")
    db.delete(category_db)
    db.commit()
    return {'message': 'category deleted'}