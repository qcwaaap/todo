from uuid import UUID

from fastapi import APIRouter, HTTPException, status
from sqlalchemy.ext.asyncio import async_sessionmaker
from web_fractal.db import UnitOfWork, serialize

from .dms import UserDM
from .dtos import CreateUserDTO
from .exceptions import UserConflictError, UserNotFound
from .interfaces import UserControllerABC, UserRepoABC


class UserController(UserControllerABC):
    router = APIRouter(prefix="/users", tags=["users"])
    session_maker: async_sessionmaker
    user_repo: UserRepoABC

    def init_http_routes(self) -> None:
        self.reg_route(self.create_user, methods=["POST"], path="/")
        self.reg_route(self.get_user, methods=["GET"], path="/{user_id}")

    async def create_user(self, payload: CreateUserDTO) -> UserDM:
        async with UnitOfWork(self.session_maker) as uow:
            session = uow.get_session()
            try:
                user = await self.user_repo.create(session, payload)
                await session.commit()
                await session.refresh(user)
            except UserConflictError as exc:
                raise HTTPException(status.HTTP_409_CONFLICT, str(exc)) from exc
            return serialize(UserDM, user, as_list=False)

    async def get_user(self, user_id: UUID) -> UserDM:
        async with UnitOfWork(self.session_maker) as uow:
            session = uow.get_session()
            try:
                user = await self.user_repo.get_by_id(session, user_id)
            except UserNotFound:
                raise HTTPException(status.HTTP_404_NOT_FOUND, "Пользователь не найден")
            return serialize(UserDM, user, as_list=False)
