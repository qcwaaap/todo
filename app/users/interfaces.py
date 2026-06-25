from abc import abstractmethod
from uuid import UUID

from archtool.layers.default_layer_interfaces import ABCController, ABCRepo, ABCService
from web_fractal.http.interfaces import HttpControllerABC
from sqlalchemy.ext.asyncio import AsyncSession

from .dtos import CreateUserDTO
from .dms import UserDM


class UserRepoABC(ABCRepo):
    """Доступ к данным User."""

    @abstractmethod
    async def get_by_id(self, session: AsyncSession, user_id: UUID) -> "User":  # noqa: F821
        """
        Возвращает User по id.
        Бросает UserNotFound, если не найден.
        """
        ...

    @abstractmethod
    async def create(self, session: AsyncSession, dto: CreateUserDTO) -> "User":  # noqa: F821
        """
        Создаёт нового User.
        Бросает UserConflictError, если email уже занят.
        """
        ...


class UserServiceABC(ABCService):
    """Бизнес-логика домена User."""

    @abstractmethod
    async def get_by_id(self, session: AsyncSession, user_id: UUID) -> "User":  # noqa: F821
        """
        Возвращает User по id.
        Бросает UserNotFound, если не найден.
        """
        ...


class UserControllerABC(ABCController, HttpControllerABC):
    """HTTP API для User."""

    @abstractmethod
    async def create_user(self, payload: CreateUserDTO) -> UserDM: ...

    @abstractmethod
    async def get_user(self, user_id: UUID) -> UserDM: ...
