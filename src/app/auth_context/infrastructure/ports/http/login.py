from fastapi import APIRouter

from app.auth_context.applications.auth import auth_app_impl
from app.auth_context.domains.dto.auth_response import AuthResponseDTO
from app.auth_context.domains.dto.login_request import LoginRequestDTO

router = APIRouter()


@router.post('/login/', response_model=AuthResponseDTO)
async def auth_login(data: LoginRequestDTO) -> AuthResponseDTO:
    """Login a user and return JWT token."""
    return await auth_app_impl.login(data)
