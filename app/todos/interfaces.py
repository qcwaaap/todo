from abc import abstractmethod
from uuid import UUID

from archtool.layers.default_layer_interfaces import ABCController, ABCRepo, ABCService
from web_fractal.http.interfaces import HttpControllerABC
from sqlalchemy.ext.asyncio import AsyncSession

from .dtos import CreateTodoDTO
from .dms import TodoDM


class TodoRepoABC(ABCRepo):
    """Доступ к данным Todo."""

    @abstractmethod
    async def create(self, session: AsyncSession, dto: CreateTodoDTO) -> "Todo":  # noqa: F821
        """Создаёт новую Todo-задачу."""
        ...

    @abstractmethod
    async def list_by_user(self, session: AsyncSession, user_id: UUID) -> list["Todo"]:  # noqa: F821
        """Возвращает все задачи пользователя."""
        ...

    @abstractmethod
    async def get_by_id(self, session: AsyncSession, todo_id: UUID) -> "Todo":  # noqa: F821
        """
        Возвращает Todo по id.
        Бросает TodoNotFound, если не найдено.
        """
        ...

    @abstractmethod
    async def mark_complete(self, session: AsyncSession, todo_id: UUID) -> "Todo":  # noqa: F821
        """
        Отмечает задачу как выполненную.
        Бросает TodoNotFound, если не найдено.
        """
        ...


class TodoServiceABC(ABCService):
    """Бизнес-логика домена Todo с кросс-модульной зависимостью от UserServiceABC."""

    @abstractmethod
    async def create_for_user(self, session: AsyncSession, dto: CreateTodoDTO) -> "Todo":  # noqa: F821
        """
        Создаёт задачу, предварительно проверяя существование пользователя.
        Бросает UserNotFound, если пользователь не найден.
        """
        ...


class TodoControllerABC(ABCController, HttpControllerABC):
    """HTTP API для Todo."""

    @abstractmethod
    async def create_todo(self, payload: CreateTodoDTO) -> TodoDM: ...

    @abstractmethod
    async def list_todos(self, user_id: UUID) -> list[TodoDM]: ...

    @abstractmethod
    async def complete_todo(self, todo_id: UUID) -> TodoDM: ...
