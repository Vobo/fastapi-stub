from dddesign.structure.applications import Application

from app.auth_context.domains.dto.auth_response import AuthResponseDTO
from app.auth_context.domains.dto.login_request import LoginRequestDTO
from app.auth_context.domains.dto.register_request import RegisterRequestDTO
from app.auth_context.domains.entities.user import User
from app.auth_context.domains.errors.auth_errors import InvalidCredentialsError, UserAlreadyExistsError
from app.auth_context.infrastructure.repositories.user_repository import UserRepository, user_repository_impl
from app.auth_context.services.auth_service import AuthService, auth_service_impl


class AuthApp(Application):
    user_repo: UserRepository = user_repository_impl
    auth_service: AuthService = auth_service_impl

    async def register(self, data: RegisterRequestDTO) -> AuthResponseDTO:
        """Register a new user."""
        # Check if user already exists
        existing_user = await self.user_repo.get_by_email(data.email)
        if existing_user:
            raise UserAlreadyExistsError()

        # Hash password and create user
        hashed_password = self.auth_service.hash_password(data.password)
        user = User(email=data.email, hashed_password=hashed_password)

        # Save to database
        await self.user_repo.create(user)

        # Generate JWT token
        access_token = self.auth_service.create_access_token(str(user.user_id))

        return AuthResponseDTO(access_token=access_token)

    async def login(self, data: LoginRequestDTO) -> AuthResponseDTO:
        """Login a user and return JWT token."""
        # Get user by email
        user = await self.user_repo.get_by_email(data.email)
        if not user:
            raise InvalidCredentialsError()

        # Verify password
        if not self.auth_service.verify_password(data.password, user.hashed_password):
            raise InvalidCredentialsError()

        # Generate JWT token
        access_token = self.auth_service.create_access_token(str(user.user_id))

        return AuthResponseDTO(access_token=access_token)


auth_app_impl = AuthApp()
