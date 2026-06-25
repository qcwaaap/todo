from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .dtos import CreateTodoDTO
from .exceptions import TodoNotFound
from .interfaces import TodoRepoABC
from .models import Todo


class TodoRepo(TodoRepoABC):
    """Репозиторий Todo."""

    async def create(self, session: AsyncSession, dto: CreateTodoDTO) -> Todo:
        todo = Todo(title=dto.title, user_id=dto.user_id)
        session.add(todo)
        await session.flush()
        await session.refresh(todo)
        return todo

    async def list_by_user(self, session: AsyncSession, user_id: UUID) -> list[Todo]:
        stmt = select(Todo).where(Todo.user_id == user_id)
        result = await session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_id(self, session: AsyncSession, todo_id: UUID) -> Todo:
        todo = await session.get(Todo, todo_id)
        if todo is None:
            raise TodoNotFound(todo_id)
        return todo

    async def mark_complete(self, session: AsyncSession, todo_id: UUID) -> Todo:
        todo = await session.get(Todo, todo_id)
        if todo is None:
            raise TodoNotFound(todo_id)
        todo.completed = True
        session.add(todo)
        await session.flush()
        await session.refresh(todo)
        return todo
