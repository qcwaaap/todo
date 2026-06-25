from uuid import UUID


class UserError(Exception):
    """Базовое доменное исключение User."""


class UserNotFound(UserError):
    def __init__(self, user_id: UUID):
        self.user_id = user_id
        super().__init__(f"User {user_id} не найден")


class UserConflictError(UserError):
    def __init__(self, field: str, value: str):
        self.field = field
        self.value = value
        super().__init__(f"User с {field}={value} уже существует")
