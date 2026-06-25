from uuid import UUID

from pydantic import EmailStr

from web_fractal.dtos import Base


class UserDM(Base):
    id: UUID
    email: EmailStr
    name: str
