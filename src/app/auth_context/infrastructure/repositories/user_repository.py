from sqlmodel import select

from dddesign.structure.infrastructure.repositories import Repository

from config.databases.postgres import Atomic

from app.auth_context.domains.entities.user import User
from app.auth_context.infrastructure.models.user_model import UserModel


class UserRepository(Repository):
    @staticmethod
    async def get_by_filters(email: str) -> User | None:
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

    @staticmethod
    async def update(user: User) -> None:
        """Update a user."""
        async with Atomic() as session:
            instance = await session.get(UserModel, user.user_id)
            if instance:
                instance.email = user.email
                instance.hashed_password = user.hashed_password
                await session.flush()


user_repository_impl = UserRepository()
