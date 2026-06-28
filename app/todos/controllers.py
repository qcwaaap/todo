from uuid import UUID

from fastapi import APIRouter, HTTPException, status
from sqlalchemy.ext.asyncio import async_sessionmaker
from web_fractal.db import UnitOfWork, serialize

from app.users.exceptions import UserNotFound

from .dms import TodoDM
from .dtos import CreateTodoDTO
from .exceptions import TodoNotFound
from .interfaces import TodoControllerABC, TodoRepoABC, TodoServiceABC


class TodoController(TodoControllerABC):
    router = APIRouter(prefix="/todos", tags=["todos"])
    session_maker: async_sessionmaker
    todo_repo: TodoRepoABC
    todo_service: TodoServiceABC

    def init_http_routes(self) -> None:
        self.reg_route(self.create_todo, methods=["POST"], path="/")
        self.reg_route(self.list_todos, methods=["GET"], path="/")
        self.reg_route(self.complete_todo, methods=["PATCH"], path="/{todo_id}/complete")

    async def create_todo(self, payload: CreateTodoDTO) -> TodoDM:
        async with UnitOfWork(self.session_maker) as uow:
            session = uow.get_session()
            try:
                todo = await self.todo_service.create_for_user(session, payload)
                await session.commit()
                await session.refresh(todo)
            except UserNotFound as exc:
                raise HTTPException(status.HTTP_404_NOT_FOUND, str(exc)) from exc
            return serialize(TodoDM, todo, as_list=False)

    async def list_todos(self, user_id: UUID) -> list[TodoDM]:
        async with UnitOfWork(self.session_maker) as uow:
            session = uow.get_session()
            todos = await self.todo_repo.list_by_user(session, user_id)
            return serialize(TodoDM, todos, as_list=True)

    async def complete_todo(self, todo_id: UUID) -> TodoDM:
        async with UnitOfWork(self.session_maker) as uow:
            session = uow.get_session()
            try:
                todo = await self.todo_repo.mark_complete(session, todo_id)
                await session.commit()
                await session.refresh(todo)
            except TodoNotFound:
                raise HTTPException(status.HTTP_404_NOT_FOUND, "Задача не найдена")
            return serialize(TodoDM, todo, as_list=False)
