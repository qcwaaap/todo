from uuid import UUID

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from .dtos import CreateUserDTO
from .exceptions import UserConflictError, UserNotFound
from .interfaces import UserRepoABC
from .models import User


class UserRepo(UserRepoABC):
    """Репозиторий User."""

    async def get_by_id(self, session: AsyncSession, user_id: UUID) -> User:
        user = await session.get(User, user_id)
        if user is None:
            raise UserNotFound(user_id)
        return user

    async def create(self, session: AsyncSession, dto: CreateUserDTO) -> User:
        user = User(email=dto.email, name=dto.name)
        session.add(user)
        try:
            await session.flush()
        except IntegrityError:
            await session.rollback()
            raise UserConflictError("email", dto.email)
        await session.refresh(user)
        return user
