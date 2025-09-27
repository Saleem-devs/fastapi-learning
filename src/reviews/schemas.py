from pydantic import BaseModel
from datetime import datetime
from typing import Optional

import uuid


class ReviewModel(BaseModel):
    id: uuid.UUID
    rating: int
    review_text: str
    user_id: Optional[uuid.UUID]
    book_id: Optional[uuid.UUID]
    created_at: datetime
    updated_at: datetime


class ReviewCreateModel(BaseModel):
    rating: int
    review_text: str
