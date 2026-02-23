from sqlmodel import select

from dddesign.structure.infrastructure.repositories import Repository

from config.databases.postgres import Atomic

from app.auth_context.domains.entities.user import User, UserId
from app.auth_context.infrastructure.models.user_model import UserModel


class UserRepository(Repository):
    EXTERNAL_ALLOWED_METHODS: set[str] | None = {'get_by_email'}

    @staticmethod
    async def get(user_id: UserId) -> User | None:
        """Get user by ID."""
        async with Atomic() as session:
            instance = await session.get(UserModel, user_id)
            return instance.to_entity() if instance else None

    @staticmethod
    async def get_by_email(email: str) -> User | None:
        """Get user by email."""
        async with Atomic() as session:
            statement = select(UserModel).where(UserModel.email == email)
            result = await session.execute(statement)
            instance = result.scalar_one_or_none()
            return instance.to_entity() if instance else None

    @staticmethod
    async def create(user: User) -> None:
        """Create a new user."""
        async with Atomic() as session:
            instance = UserModel.from_entity(user)
            session.add(instance)
            await session.flush()


user_repository_impl = UserRepository()
