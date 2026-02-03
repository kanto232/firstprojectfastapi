from typing import List

from fastapi import HTTPException, Depends, APIRouter
from my_site.database.models import UserProfile
from my_site.database.schema import UserProfileInputSchema, UserProfileOutputSchema, UserProfileListSchema
from my_site.database.db import SessionLocal
from sqlalchemy.orm import Session

user_router = APIRouter(prefix="/user", tags=['Users'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@user_router.post("/", response_model=List[UserProfileListSchema])
async def list_user(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()

@user_router.post("/{user_id}/", response_model=UserProfileOutputSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user:
        raise HTTPException(default='Мындай ID жок', status_code=404)
    return user


@user_router.get("/", response_model=List[UserProfileListSchema])
async def list_users(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()


@user_router.put(path='/{user_id}', response_model=dict)
async def update_user_profile(user_id: int, user_data: UserProfileInputSchema,
                              db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(detail='Мындай колдонуучу жок', status_code=400)

    for user_key, user_value in user_data.dict().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)
    return {'message': "Колдонуучу озгорулду"}


@user_router.delete('/{user_id}', response_model=dict)
async def delete_user_profile(user_id: int, db: Session = Depends(get_db)):
    user_profile = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_profile:
        raise HTTPException(detail='Мындай Колдонуучу Жок', status_code=404)

    db.delete(user_profile)
    db.commit()
    return {'message': 'Колдонуучу очурулду'}