from uuid import UUID
from pydantic import BaseModel, EmailStr


class UserDM(BaseModel):
    id: UUID
    email: EmailStr
    name: str

    model_config = {"from_attributes": True}
