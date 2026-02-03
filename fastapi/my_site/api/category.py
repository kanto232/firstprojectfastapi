from typing import List

from fastapi import HTTPException, Depends, APIRouter
from my_site.database.models import Category
from my_site.database.schema import CategoryInputSchema, CategoryOutputSchema
from my_site.database.db import SessionLocal
from sqlalchemy.orm import Session

category_router = APIRouter(prefix="/category", tags=['Categories'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@category_router.post("/", response_model=List[CategoryOutputSchema])
async def create_category(category: CategoryInputSchema, db: Session = Depends(get_db)):
    category_db = Category(**category.dict())
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return category_db

@category_router.get("/", response_model=List[CategoryOutputSchema])
async def list_categories(db: Session = Depends(get_db)):
    return db.query(Category).all()

@category_router.get("/{category_id}/", response_model=CategoryOutputSchema)
async def detail_category(category_id: int, db: Session = Depends(get_db)):
    item = db.query(Category).filter(Category.id == category_id).first()
    if not item:
        raise HTTPException(detail="Мындай Category жок", status_code=404)
    return item

@category_router.put(path='/{category_id}', response_model=dict)
async def update_category(category_id: int, category: CategoryInputSchema,
                          db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if not category_db:
        raise HTTPException(detail='Мындай категория жок', status_code=400)
    for category_key, category_value in category.dict().items():
        setattr(category_db, category_key, category_value)

    db.commit()
    db.refresh(category_db)
    return {'message': "Категория озгорулду"}

@category_router.delete('/{category_id}', response_model=dict)
async def delete_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(detail='Мындай Категория Жок', status_code=404)
    db.delete(category)
    db.commit()
    return {'message': 'Категория очурулду'}