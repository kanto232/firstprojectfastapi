from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, DATE, ForeignKey, DateTime, Text
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime

class StatusChoice(str, PyEnum):
    gold = 'gold'
    silver = 'silver'
    bronze = 'bronze'
    simple = 'simple'

class UserProfile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(32))
    last_name: Mapped[str] = mapped_column(String(32))
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    status: Mapped[StatusChoice] = mapped_column(Enum(StatusChoice), nullable=False, default=StatusChoice.simple)
    avatar: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    date_register: Mapped[date] = mapped_column(DATE, default=date.today())

    user_review: Mapped[List["Review"]] = relationship(back_populates="user", cascade="all, delete-orphan")

    tokens: Mapped[List["RefreshToken"]] = relationship(back_populates="user_token", cascade="all, , delete-orphan")

    def __str__(self):
        return f'{self.first_name} {self.last_name}'



class Category(Base):
    __tablename__ = 'category'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_image: Mapped[str] = mapped_column(String)
    category_name: Mapped[str] = mapped_column(String(32), unique=True)

    sub_category: Mapped[List["subcategory"]] = relationship('SubCategory', back_populates='category', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.id} {self.category_name}'

class SubCategory(Base):
    __tablename__ = 'subcategory'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    subcategory_name: Mapped[str] = mapped_column(String(32), unique=True)
    category_id: Mapped[int] = mapped_column(ForeignKey('category.id'))

    category: Mapped["Category"] = relationship(Category, back_populates='sub_category')
    product_subcategory: Mapped[List["Product"]] = relationship(back_populates='subcategory', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.id} {self.subcategory_name}'


class Product(Base):
    __tablename__ = 'product'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_name: Mapped[str] = mapped_column(String(64))
    price: Mapped[int] = mapped_column(Integer)
    article: Mapped[str] = mapped_column(Integer, unique=True)
    description: Mapped[str] = mapped_column(Text)
    subcategory_id: Mapped[int] = mapped_column(ForeignKey('subcategory.id'))
    subcategory: Mapped[SubCategory] = relationship(SubCategory, back_populates='product_subcategory')
    product_video: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    product_image: Mapped[List["ProductImage"]] = relationship(back_populates='product', cascade='all, delete-orphan')
    product_review: Mapped[List['Review']] = relationship(back_populates='product', cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.id} {self.product_name}'


class ProductImage(Base):
    __tablename__ = 'product_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))

    product: Mapped["Product"] = relationship(
        back_populates="product_image"
    )
    image: Mapped[str] = mapped_column(String)

    def __str__(self):
        return f'{self.id}'



class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user: Mapped["UserProfile"] = relationship(back_populates="user_review")
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product: Mapped["Product"] = relationship(back_populates="product_review")
    rating: Mapped[int] = mapped_column(Integer)
    text: Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    def __str__(self):
        return f'{self.id}'


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user_token: Mapped[UserProfile] = relationship(UserProfile, back_populates="tokens")
    token: Mapped[str] = mapped_column(String, nullable=False)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


    def __str__(self):
        return f'{self.id}'
