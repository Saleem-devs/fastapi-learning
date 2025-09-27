from fastapi import HTTPException, status
from src.db.models import Reviews
from src.auth.service import UserService
from src.books.service import BookService
from .schemas import ReviewCreateModel
from sqlmodel.ext.asyncio.session import AsyncSession

user_service = UserService()
book_service = BookService()


class Reviewservice:
    async def add_review_to_book(
        self,
        user_email: str,
        book_id: str,
        review_data: ReviewCreateModel,
        session: AsyncSession,
    ):
        try:
            book = await book_service.get_book(book_id, session)
            user = await user_service.get_user(user_email, session)

            review_data_dic = review_data.model_dump()
            new_review = Reviews(**review_data_dic)

            new_review.user = user
            new_review.book = book

            if not book:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Book not found",
                )
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found",
                )

            session.add(new_review)
            await session.commit()

            return new_review
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Oops! Something went wrong",
            )
