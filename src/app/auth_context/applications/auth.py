from datetime import datetime, timedelta, timezone

from dddesign.structure.applications import Application

from config.entrypoints.dramatiq import dramatiq_facade_impl

from app.auth_context.applications.email import EmailApp, email_app_impl
from app.auth_context.domains.dto.auth_response import AuthResponseDTO
from app.auth_context.domains.dto.login_request import LoginRequestDTO
from app.auth_context.domains.dto.password_reset_confirm import PasswordResetConfirmDTO
from app.auth_context.domains.dto.password_reset_request import PasswordResetRequestDTO
from app.auth_context.domains.dto.register_request import RegisterRequestDTO
from app.auth_context.domains.entities.password_reset_token import PasswordResetToken
from app.auth_context.domains.entities.user import User
from app.auth_context.domains.errors.auth_errors import InvalidCredentialsError, UserAlreadyExistsError
from app.auth_context.domains.value_objects.reset_token import ResetToken
from app.auth_context.infrastructure.repositories.password_reset_token_repository import (
    PasswordResetTokenRepository,
    password_reset_token_repository_impl,
)
from app.auth_context.infrastructure.repositories.user_repository import UserRepository, user_repository_impl
from app.auth_context.services.auth_service import AuthService, auth_service_impl


class AuthApp(Application):
    user_repo: UserRepository = user_repository_impl
    password_reset_token_repo: PasswordResetTokenRepository = password_reset_token_repository_impl
    email_app: EmailApp = email_app_impl
    auth_service: AuthService = auth_service_impl

    async def register(self, data: RegisterRequestDTO) -> AuthResponseDTO:
        """Register a new user."""
        # Check if user already exists
        existing_user = await self.user_repo.get_by_filters(email=data.email)
        if existing_user:
            raise UserAlreadyExistsError()

        # Hash password and create user
        hashed_password = self.auth_service.hash_password(data.password)
        user = User(email=data.email, hashed_password=hashed_password)

        # Save to database
        await self.user_repo.create(user)

        # Send welcome email asynchronously
        dramatiq_facade_impl.send_task(
            task_name='auth_send_welcome_email_task',
            email=data.email,
        )

        # Generate JWT token
        access_token = self.auth_service.create_access_token(str(user.user_id))

        return AuthResponseDTO(access_token=access_token)

    async def login(self, data: LoginRequestDTO) -> AuthResponseDTO:
        """Login a user and return JWT token."""
        # Get user by email
        user = await self.user_repo.get_by_filters(email=data.email)
        if not user:
            raise InvalidCredentialsError()

        # Verify password
        if not self.auth_service.verify_password(data.password, user.hashed_password):
            raise InvalidCredentialsError()

        # Generate JWT token
        access_token = self.auth_service.create_access_token(str(user.user_id))

        return AuthResponseDTO(access_token=access_token)

    async def request_password_reset(self, data: PasswordResetRequestDTO) -> None:
        """Request password reset - generates token and sends email."""
        # Get user by email
        user = await self.user_repo.get_by_filters(email=data.email)

        # Always return success to avoid email enumeration attacks
        if not user:
            return

        # Generate reset token
        reset_token = ResetToken.generate()

        # Set token expiration (1 hour)
        expires_at = datetime.now(timezone.utc) + timedelta(hours=1)

        # Create password reset token record
        password_reset_token = PasswordResetToken(
            email=data.email, token=reset_token.token, expires_at=expires_at
        )
        await self.password_reset_token_repo.create(password_reset_token)

        # Send reset email asynchronously
        dramatiq_facade_impl.send_task(
            task_name='auth_send_password_reset_email_task',
            email=data.email,
            reset_token=reset_token.token,
        )

    async def reset_password(self, data: PasswordResetConfirmDTO) -> None:
        """Reset password using token."""
        # Get reset token
        reset_token_entity = await self.password_reset_token_repo.get_by_filters(
            email=data.email, token=data.token
        )
        if not reset_token_entity:
            raise InvalidCredentialsError()

        # Check if token is already used
        if reset_token_entity.used_at:
            raise InvalidCredentialsError()

        # Check if token is expired
        if reset_token_entity.expires_at < datetime.now(timezone.utc):
            raise InvalidCredentialsError()

        # Get user by email
        user = await self.user_repo.get_by_filters(email=data.email)
        if not user:
            raise InvalidCredentialsError()

        # Hash new password
        hashed_password = self.auth_service.hash_password(data.new_password)

        # Update user password
        user.hashed_password = hashed_password
        await self.user_repo.update(user)

        # Mark token as used
        reset_token_entity.used_at = datetime.now(timezone.utc)
        await self.password_reset_token_repo.update(reset_token_entity)

    async def cleanup_expired_tokens(self) -> int:
        """Clean up expired password reset tokens. Returns number of deleted tokens."""
        # Get all expired tokens
        expired_tokens = await self.password_reset_token_repo.get_list()

        # Delete each expired token
        for token in expired_tokens:
            await self.password_reset_token_repo.delete(token)

        return len(expired_tokens)


auth_app_impl = AuthApp()
