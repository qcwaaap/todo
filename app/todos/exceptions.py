from uuid import UUID


class TodoError(Exception):
    """Базовое доменное исключение Todo."""


class TodoNotFound(TodoError):
    def __init__(self, todo_id: UUID):
        self.todo_id = todo_id
        super().__init__(f"Todo {todo_id} не найдено")
