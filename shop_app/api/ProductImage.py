from fastapi import APIRouter, Depends, HTTPException
from shop_app.database.models import ProductImage
from shop_app.database.schema import ProductImageOutSchema, ProductImageInputSchema
from shop_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

product_image_router = APIRouter(prefix='/product_image', tags=['ProductImage CRUD'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@product_image_router.post('/', response_model=ProductImageOutSchema)
async def create_product_image(product_images: ProductImageInputSchema, db: Session = Depends(get_db)):
    product_image_db = ProductImage(**product_images.dict())
    db.add(product_image_db)
    db.commit()
    db.refresh(product_image_db)
    return product_image_db


@product_image_router.get('/', response_model=List[ProductImageOutSchema])
async def list_product_image(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()


@product_image_router.get('/{product_image_id}/', response_model=ProductImageOutSchema)
async def detail_product_image(product_images_id: int, db: Session = Depends(get_db)):
    product_image = db.query(ProductImage).filter(ProductImage.id==product_images_id).first()
    if not product_image:
        raise HTTPException(status_code=400, detail='Мындай id жок')

    return product_image


@product_image_router.put('/{product_image_id}/', response_model=dict)
async def update_product_image(product_image_id: int, product_image: ProductImageInputSchema,
                          db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id==product_image_id).first()
    if not product_image_db:
        raise HTTPException(status_code=400, detail='Мындай product_image жок')

    for product_image_key, product_image_value in product_image.dict().items():
        setattr(product_image_db, product_image_key, product_image_value)

    db.commit()
    db.refresh(product_image_db)
    return {'message': 'Product_image озгорулду'}



@product_image_router.delete('/{product_image_id}/', response_model=dict)
async def delete_product_image(product_image_id: int, db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image_db:
        raise HTTPException(status_code=400, detail='Мындай product_image жок')

    db.delete(product_image_db)
    db.commit()
    return {'massege': 'Product_image удален'}
