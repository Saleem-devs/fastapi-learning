from pydantic import BaseModel, Field, EmailStr, model_validator, field_validator
import uuid
from datetime import datetime
from typing import List
from src.books.schemas import Book
from src.reviews.schemas import ReviewModel


class UserCreateModel(BaseModel):
    username: str = Field(min_length=2, max_length=30)
    email: EmailStr
    first_name: str = Field(min_length=2)
    last_name: str = Field(min_length=2)
    password: str
    confirm_password: str

    @field_validator("username")
    def username_cannot_have_spaces(cls, v):
        if " " in v:
            raise ValueError("Username cannot contain spaces")
        return v

    @field_validator("password")
    def password_strength(cls, v):
        errors = []
        if len(v) < 8:
            errors.append("8 characters")
        if not any(char.isdigit() for char in v):
            errors.append("one digit")
        if not any(char.isupper() for char in v):
            errors.append("one uppercase letter")
        if not any(char.islower() for char in v):
            errors.append("one lowercase letter")
        if not any(char in "!@#$%^&*()-_=+[]{};:,.<>?/|`~" for char in v):
            errors.append("one special character")

        if errors:
            raise ValueError(f"Password must contain at least: {', '.join(errors)}")

        return v

    @model_validator(mode="after")
    def passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self


class UserLoginModel(BaseModel):
    email: EmailStr
    password: str


class UserModel(BaseModel):
    uid: uuid.UUID
    username: str
    email: str
    first_name: str
    last_name: str
    is_verified: bool
    password_hash: str = Field(exclude=True)
    created_at: datetime
    updated_at: datetime


class UserBooksModel(UserModel):
    books: List[Book]
    reviews: List[ReviewModel]


class EmailModel(BaseModel):
    addresses: List[EmailStr]
