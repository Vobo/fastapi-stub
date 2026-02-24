from fastapi import APIRouter

from app.auth_context.applications.auth import auth_app_impl
from app.auth_context.domains.dto.password_reset_request import PasswordResetRequestDTO

router = APIRouter()


@router.post('/password-reset/request/', status_code=204)
async def auth_request_password_reset(data: PasswordResetRequestDTO) -> None:
    """Request password reset - sends email with reset link."""
    await auth_app_impl.request_password_reset(data)
