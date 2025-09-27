from src.db.models import User
from .schemas import UserCreateModel
from .utils import generate_password_hash, verify_password
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select


class UserService:
    async def get_user(self, email: str, session: AsyncSession):
        statement = select(User).where(User.email == email)
        result = await session.exec(statement)
        user = result.first()

        return user

    async def user_exists(self, email: str, session: AsyncSession):
        user = await self.get_user(email, session)

        return True if user is not None else False

    async def create_user(self, user_data: UserCreateModel, session: AsyncSession):
        if await self.user_exists(user_data.email, session):
            raise ValueError("Email already registered")

        user_data_dict = user_data.model_dump(exclude={"confirm_password"})
        password = user_data_dict.pop("password")
        user_data_dict["password_hash"] = generate_password_hash(password)
        user_data_dict["role"] = "user"

        new_user = User(**user_data_dict)
        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)
        return new_user
