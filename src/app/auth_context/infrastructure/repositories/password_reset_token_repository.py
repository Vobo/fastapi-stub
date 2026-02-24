from datetime import datetime

from sqlmodel import select

from dddesign.structure.infrastructure.repositories import Repository

from config.databases.postgres import Atomic

from app.auth_context.domains.entities.password_reset_token import PasswordResetToken
from app.auth_context.infrastructure.models.password_reset_token_model import PasswordResetTokenModel


class PasswordResetTokenRepository(Repository):
    @staticmethod
    async def get_by_filters(email: str, token: str) -> PasswordResetToken | None:
        """Get reset token by email and token string."""
        async with Atomic() as session:
            statement = (
                select(PasswordResetTokenModel)
                .where(PasswordResetTokenModel.email == email)
                .where(PasswordResetTokenModel.token == token)
            )
            result = await session.execute(statement)
            instance = result.scalar_one_or_none()
            return instance.to_entity() if instance else None

    @staticmethod
    async def get_list() -> list[PasswordResetToken]:
        """Get all expired tokens."""
        async with Atomic() as session:
            statement = select(PasswordResetTokenModel).where(PasswordResetTokenModel.expires_at < datetime.now())
            result = await session.execute(statement)
            instances = result.scalars().all()
            return [instance.to_entity() for instance in instances]

    @staticmethod
    async def create(token: PasswordResetToken) -> None:
        """Create a new password reset token."""
        async with Atomic() as session:
            instance = PasswordResetTokenModel.from_entity(token)
            session.add(instance)
            await session.flush()

    @staticmethod
    async def update(token: PasswordResetToken) -> None:
        """Update a password reset token."""
        async with Atomic() as session:
            instance = await session.get(PasswordResetTokenModel, token.password_reset_token_id)
            if instance:
                instance.email = token.email
                instance.token = token.token
                instance.expires_at = token.expires_at
                instance.used_at = token.used_at
                await session.flush()

    @staticmethod
    async def delete(token: PasswordResetToken) -> None:
        """Delete a password reset token."""
        async with Atomic() as session:
            instance = await session.get(PasswordResetTokenModel, token.password_reset_token_id)
            if instance:
                await session.delete(instance)
                await session.flush()


password_reset_token_repository_impl = PasswordResetTokenRepository()
