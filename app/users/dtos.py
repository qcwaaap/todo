from pydantic import EmailStr

from web_fractal.dtos import Base


class CreateUserDTO(Base):
    email: EmailStr
    name: str
