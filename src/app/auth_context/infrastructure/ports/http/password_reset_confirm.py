from fastapi import APIRouter

from app.auth_context.applications.auth import auth_app_impl
from app.auth_context.domains.dto.password_reset_confirm import PasswordResetConfirmDTO

router = APIRouter()


@router.post('/password-reset/confirm/', status_code=204)
async def auth_reset_password(data: PasswordResetConfirmDTO) -> None:
    """Reset password using token."""
    await auth_app_impl.reset_password(data)
