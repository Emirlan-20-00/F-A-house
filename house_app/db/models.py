from .database import Base

from enum import Enum as PyEnum
from sqlalchemy import ForeignKey, String, Integer, DateTime, Enum, Text, Boolean, DECIMAL
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import Optional, List


class USER_ROLE(str, PyEnum):
    buyer = 'Buyer'
    seller = 'Seller'


class Profile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    username: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    ph_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    status: Mapped[USER_ROLE] = mapped_column(Enum(USER_ROLE))
    password: Mapped[str] = mapped_column(String, nullable=False)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    commentator: Mapped[list['Review']] = relationship('Review', back_populates='author',
                                                       cascade='all, delete-orphan', foreign_keys='Review.author_id')
    recipient_comment: Mapped[list['Review']] = relationship('Review', back_populates='seller',
                                                             cascade='all, delete-orphan', foreign_keys='Review.seller_id')
    seller_property: Mapped[list['Property']] = relationship('Property', back_populates='seller',
                                                             cascade='all, delete-orphan')

    def __repr__(self):
        return self.username


class PROPERTY_TYPES(str, PyEnum):
    apartment = 'Apartment'
    house = 'House'
    land = 'Land'
    commercial = 'Commercial'


class Property(Base):
    __tablename__ = 'property'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    title: Mapped[str] = mapped_column(String(40), nullable=True)
    types: Mapped[PROPERTY_TYPES] = mapped_column(Enum(PROPERTY_TYPES), default=PROPERTY_TYPES.apartment)
    description: Mapped[str] = mapped_column(Text)
    region: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    city: Mapped[str] = mapped_column(String(35))
    address: Mapped[str] = mapped_column(String(50))
    area: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    price: Mapped[int] = mapped_column(Integer, default=1)
    rooms: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    images: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    documents: Mapped[bool] = mapped_column(Boolean, default=True)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    seller_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    seller: Mapped[Profile] = relationship(Profile, back_populates='seller_property')

    def __repr__(self):
        return self.title


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    comment: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    rating: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    author_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    author: Mapped[Profile] = relationship(Profile, back_populates='commentator', foreign_keys=[author_id])

    seller_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    seller: Mapped[Profile] = relationship(Profile, back_populates='recipient_comment', foreign_keys=[seller_id])








































