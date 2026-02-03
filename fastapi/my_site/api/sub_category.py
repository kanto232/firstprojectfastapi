from typing import List

from fastapi import HTTPException, Depends, APIRouter
from my_site.database.models import SubCategory
from my_site.database.schema import SubCategoryInputSchema, SubCategoryOutputSchema
from my_site.database.db import SessionLocal
from sqlalchemy.orm import Session

subcategory_router = APIRouter(prefix="/subcategory", tags=['SubCategories'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@subcategory_router.post("/", response_model=List[SubCategoryOutputSchema])
async def create_subcategory(subcategory: SubCategoryInputSchema, db: Session = Depends(get_db)):
    subcategory_db = SubCategory(**subcategory.dict())
    db.add(subcategory_db)
    db.commit()
    db.refresh(subcategory_db)
    return subcategory_db

@subcategory_router.get("/", response_model=List[SubCategoryOutputSchema])
async def list_subcategories(db: Session = Depends(get_db)):
    return db.query(SubCategory).all()

@subcategory_router.get("/{subcategory_id}/", response_model=SubCategoryOutputSchema)
async def detail_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory:
        raise HTTPException(detail="Мындай SubCategory жок", status_code=404)
    return subcategory


@subcategory_router.put(path='/{subcategory_id}', response_model=dict)
async def update_subcategory(subcategory_id: int, subcategory: SubCategoryInputSchema,
                             db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(detail='Мындай подкатегория жок', status_code=400)

    for subcategory_key, subcategory_value in subcategory.dict().items():
        setattr(subcategory_db, subcategory_key, subcategory_value)

    db.commit()
    db.refresh(subcategory_db)
    return {'message': "Подкатегория озгорулду"}


@subcategory_router.delete('/{subcategory_id}', response_model=dict)
async def delete_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory:
        raise HTTPException(detail='Мындай Подкатегория Жок', status_code=404)

    db.delete(subcategory)
    db.commit()
    return {'message': 'Подкатегория очурулду'}