from typing import List

from fastapi import HTTPException, Depends, APIRouter
from my_site.database.models import ProductImage
from my_site.database.schema import ProductImageInputSchema, ProductImageOutputSchema
from my_site.database.db import SessionLocal
from sqlalchemy.orm import Session

productimage_router = APIRouter(prefix="/productimage", tags=['ProductImages'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@productimage_router.post("/", response_model=List[ProductImageOutputSchema])
async def create_user(productimage: ProductImageInputSchema, db: Session = Depends(get_db)):
    productimage_db = ProductImage(**productimage.dict())
    db.add(productimage_db)
    db.commit()
    db.refresh(productimage_db)
    return productimage_db

@productimage_router.get("/", response_model=List[ProductImageOutputSchema])
async def list_product_images(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()

@productimage_router.get("/{image_id}/", response_model=ProductImageOutputSchema)
async def detail_product_image(image_id: int, db: Session = Depends(get_db)):
    image = db.query(ProductImage).filter(ProductImage.id == image_id).first()
    if not image:
        raise HTTPException(detail="Мындай Product Image жок", status_code=404)
    return image


@productimage_router.put(path='/{product_image_id}', response_model=dict)
async def update_product_image(product_image_id: int, product_image: ProductImageInputSchema,
                               db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image_db:
        raise HTTPException(detail='Мындай картинка жок', status_code=400)

    for image_key, image_value in product_image.dict().items():
        setattr(product_image_db, image_key, image_value)

    db.commit()
    db.refresh(product_image_db)
    return {'message': "Картинка озгорулду"}


@productimage_router.delete('/{product_image_id}', response_model=dict)
async def delete_product_image(product_image_id: int, db: Session = Depends(get_db)):
    product_image = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image:
        raise HTTPException(detail='Мындай Картинка Жок', status_code=404)

    db.delete(product_image)
    db.commit()
    return {'message': 'Картинка очурулду'}