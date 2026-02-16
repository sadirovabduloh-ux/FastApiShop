from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.db import SessionLocal
from mysite.database.models import Review
from mysite.database.schema import (
    ReviewInputSchema,
    ReviewOutSchema
)

review_router = APIRouter(prefix="/reviews", tags=["Reviews"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@review_router.post("/", response_model=ReviewOutSchema)
def create_review(review: ReviewInputSchema, db: Session = Depends(get_db)):
    db_review = Review(**review.dict())
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


@review_router.get("/", response_model=List[ReviewOutSchema])
def list_reviews(db: Session = Depends(get_db)):
    return db.query(Review).all()

@review_router.get("/{reviews_id}", response_model=ReviewOutSchema)
def detail_reviews(reviews_id: int, db: Session = Depends(get_db)):
    reviews = db.query(Review).filter(Review.id == reviews_id).first()
    if not reviews:
        raise HTTPException(status_code=404, detail="reviews not found")
    return reviews


@review_router.put("/{reviews_id}/", response_model=dict)
async def update_reviews(reviews_id: int, reviews: ReviewInputSchema,
                      db: Session = Depends(get_db)):
    reviews_db = db.query(Review).filter(Review.id == reviews_id).first()
    if not reviews_db:
        raise HTTPException(status_code=404, detail="reviews not found")
    for reviews_key, reviews_value in reviews.dict().items():
        setattr(reviews_db, reviews_key, reviews_value)

    db.commit()
    db.refresh(reviews_db)
    return {'message': 'reviews updated'}


@review_router.delete("/{reviews_id}/", response_model=dict)
async def delete_reviews(reviews_id: int, db: Session = Depends(get_db)):
    reviews_db = db.query(Review).filter(Review.id == reviews_id).first()
    if not reviews_db:
        raise HTTPException(status_code=404, detail="reviews not found")
    db.delete(reviews_db)
    db.commit()
    return {'message': 'reviews deleted'}