from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import USER_ROLE, PROPERTY_TYPES
from datetime import datetime


class ProfileSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    ph_number: Optional[str]
    status: USER_ROLE
    password: str
    created_date: datetime

    class Config:
        from_attributes = True


class PropertyShortSchema(BaseModel):
    id: int
    title: str

    class Config:
        from_attributes = True


class PropertyCreateSchema(BaseModel):
    title: str
    seller_id: int
    types: PROPERTY_TYPES
    description: str
    region: Optional[str]
    city: str
    address: str
    area: Optional[str]
    price: int
    rooms: Optional[int]
    images: Optional[str]
    documents: bool = True

    class Config:
        from_attributes = True


class PropertyGetSchema(BaseModel):
    id: int
    title: str
    seller_id: int
    types: PROPERTY_TYPES
    description: str
    region: Optional[str] = None
    city: str
    address: str
    area: Optional[str]
    price: int
    rooms: Optional[int] = None
    images: Optional[str] = None
    documents: bool
    created_date: datetime

    class Config:
        from_attributes = True


class ReviewSchema(BaseModel):
    id: int
    comment: Optional[str]
    rating: Optional[int]
    created_date: datetime

    class Config:
        from_attributes = True


class HousePredictSchema(BaseModel):
    GrLivArea: int
    YearBuilt: int
    GarageCars: int
    TotalBsmtSF: int
    FullBath: int
    OverallQual: int
    Neighborhood: str













