from fastapi import APIRouter, Depends
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.models import User
from src.db.main import get_session
from src.auth.dependencies import get_current_user
from .service import Reviewservice
from .schemas import ReviewCreateModel

review_router = APIRouter()
review_service = Reviewservice()


@review_router.post("/book/{book_id}")
async def add_review_to_book(
    book_id: str,
    review_data: ReviewCreateModel,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
):
    new_review = await review_service.add_review_to_book(
        current_user.email, book_id, review_data, session
    )

    return new_review
