from uuid import UUID

from web_fractal.dtos import Base


class TodoDM(Base):
    id: UUID
    title: str
    completed: bool
    user_id: UUID
