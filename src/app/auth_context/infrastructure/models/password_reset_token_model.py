from datetime import datetime
from uuid import UUID

from sqlmodel import Field

from share.sqlmodel.models.base import BaseSQLModel
from share.sqlmodel.models.mixins.dates import DatesMixin

from app.auth_context.domains.entities.password_reset_token import PasswordResetToken


class PasswordResetTokenModel(BaseSQLModel[PasswordResetToken], DatesMixin, table=True):
    password_reset_token_id: UUID = Field(primary_key=True)
    email: str = Field(index=True)
    token: str = Field(unique=True, index=True)
    expires_at: datetime
    used_at: datetime | None = Field(default=None)
