from fastapi import APIRouter

from app.auth_context.applications.auth import auth_app_impl
from app.auth_context.domains.dto.auth_response import AuthResponseDTO
from app.auth_context.domains.dto.register_request import RegisterRequestDTO

router = APIRouter()


@router.post('/register/', response_model=AuthResponseDTO, status_code=201)
async def auth_register(data: RegisterRequestDTO) -> AuthResponseDTO:
    """Register a new user."""
    return await auth_app_impl.register(data)
