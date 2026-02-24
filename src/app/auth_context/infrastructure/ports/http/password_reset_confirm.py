from fastapi import APIRouter

from app.auth_context.applications.auth import auth_app_impl
from app.auth_context.domains.dto.password_reset_confirm import PasswordResetConfirmDTO
from app.auth_context.domains.errors.auth_errors import InvalidCredentialsError

router = APIRouter()


@router.post(
    '/password-reset/confirm/',
    status_code=204,
    responses={
        401: {
            'description': 'Invalid or expired reset token',
            'content': {
                'application/json': {'example': {'status_code': 401, 'errors': [{'message': InvalidCredentialsError.message}]}}
            },
        }
    },
)
async def auth_reset_password(data: PasswordResetConfirmDTO) -> None:
    """Reset password using token."""
    await auth_app_impl.reset_password(data)
