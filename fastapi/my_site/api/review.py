from typing import List

from fastapi import HTTPException, Depends, APIRouter
from my_site.database.models import Review
from my_site.database.schema import ReviewInputSchema, ReviewOutputSchema
from my_site.database.db import SessionLocal
from sqlalchemy.orm import Session

review_router = APIRouter(prefix="/review", tags=['Reviews'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@review_router.post("/", response_model=List[ReviewOutputSchema])
async def create_review(review: ReviewInputSchema, db: Session = Depends(get_db)):
    review_db = Review(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db

@review_router.get("/", response_model=List[ReviewOutputSchema])
async def list_reviews(db: Session = Depends(get_db)):
    return db.query(Review).all()

@review_router.get("/{review_id}/", response_model=ReviewOutputSchema)
async def detail_review(review_id: int, db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(detail="Мындай Review жок", status_code=404)
    return review


@review_router.put(path='/{review_id}', response_model=dict)
async def update_review(review_id: int, review: ReviewInputSchema,
                        db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if not review_db:
        raise HTTPException(detail='Мындай отзыв жок', status_code=400)

    for review_key, review_value in review.dict().items():
        setattr(review_db, review_key, review_value)

    db.commit()
    db.refresh(review_db)
    return {'message': "Отзыв озгорулду"}


@review_router.delete('/{review_id}', response_model=dict)
async def delete_review(review_id: int, db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(detail='Мындай Отзыв Жок', status_code=404)

    db.delete(review)
    db.commit()
    return {'message': 'Отзыв очурулду'}