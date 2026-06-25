from sqlalchemy.ext.asyncio import AsyncSession

# Кросс-модульная зависимость: импортируем только интерфейс, не конкретный класс
from app.users.interfaces import UserServiceABC

from .dtos import CreateTodoDTO
from .interfaces import TodoRepoABC, TodoServiceABC
from .models import Todo


class TodoService(TodoServiceABC):
    """
    Сервис Todo.
    Кросс-модульная зависимость: user_service: UserServiceABC.
    archtool разрешит её автоматически на этапе inject().
    """

    todo_repo: TodoRepoABC
    user_service: UserServiceABC  # cross-domain — только через интерфейс!

    async def create_for_user(self, session: AsyncSession, dto: CreateTodoDTO) -> Todo:
        """
        Проверяет существование пользователя (бросит UserNotFound если нет),
        затем создаёт задачу.
        """
        await self.user_service.get_by_id(session, dto.user_id)
        return await self.todo_repo.create(session, dto)
