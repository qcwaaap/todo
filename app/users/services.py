from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from .interfaces import UserRepoABC, UserServiceABC
from .models import User


class UserService(UserServiceABC):
    """Сервис User — предоставляет cross-domain доступ к данным пользователя."""

    user_repo: UserRepoABC

    async def get_by_id(self, session: AsyncSession, user_id: UUID) -> User:
        """
        Возвращает User по id.
        Бросает UserNotFound, если не найден.
        """
        return await self.user_repo.get_by_id(session, user_id)
