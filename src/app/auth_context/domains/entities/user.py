from pydantic import EmailStr, Field

from dddesign.components.domains.value_objects import AutoUUID
from dddesign.structure.domains.entities import Entity


class UserId(AutoUUID):
    ...


class User(Entity):
    user_id: UserId = Field(default_factory=UserId)
    email: EmailStr
    hashed_password: str
