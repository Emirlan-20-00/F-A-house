from fastapi import Depends, HTTPException, APIRouter
from house_app.db.models import Property
from house_app.db.schema import PropertyGetSchema, PropertyCreateSchema, PropertyShortSchema
from house_app.db.database import sessionLocal
from typing import List
from sqlalchemy.orm import Session

property_router = APIRouter(prefix='/property', tags=['Property'])


async def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


@property_router.post('/', response_model=PropertyGetSchema)
async def property_create(property: PropertyCreateSchema, db: Session = Depends(get_db)):
    property_db = Property(**property.dict())
    db.add(property_db)
    db.commit()
    db.refresh(property_db)
    return property_db


@property_router.get('/', response_model=List[PropertyShortSchema])
async def property_list(db: Session = Depends(get_db)):
    return db.query(Property).all()


@property_router.get('/{property_id}', response_model=PropertyGetSchema)
async def property_detail(property_id: int, db: Session = Depends(get_db)):
    property_db = db.query(Property).filter(Property.id == property_id).first()
    if not property_db:
        raise HTTPException(status_code=404, detail='Property Not Found')
    return property_db


@property_router.put('/{property_id}', response_model=dict)
async def property_update(property: PropertyCreateSchema, property_id: int, db: Session = Depends(get_db)):
    property_db = db.query(Property).filter(Property.id == property_id).first()
    if not property_db:
        raise HTTPException(status_code=404, detail='Property Not Found')

    for property_key, property_value in property.dict().items():
        setattr(property_db, property_key, property_value)

    db.commit()
    db.refresh(property_db)
    return {'message': 'Updated'}


@property_router.delete('/{property_id}', response_model=dict)
async def property_delete(property_id: int, db: Session = Depends(get_db)):
    property_db = db.query(Property).filter(Property.id == property_id).first()
    if not property_db:
        raise HTTPException(status_code=404, detail='Property Not Found')
    db.delete(property_db)
    db.commit()
    return {'message': 'This is Property Deleted'}




































