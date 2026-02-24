from datetime import datetime

from pydantic import EmailStr, Field

from dddesign.components.domains.value_objects import AutoUUID
from dddesign.structure.domains.entities import Entity


class PasswordResetTokenId(AutoUUID):
    ...


class PasswordResetToken(Entity):
    password_reset_token_id: PasswordResetTokenId = Field(default_factory=PasswordResetTokenId)
    email: EmailStr
    token: str
    expires_at: datetime
    used_at: datetime | None = None
