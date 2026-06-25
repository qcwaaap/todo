from uuid import UUID
from pydantic import BaseModel


class TodoDM(BaseModel):
    id: UUID
    title: str
    completed: bool
    user_id: UUID

    model_config = {"from_attributes": True}
