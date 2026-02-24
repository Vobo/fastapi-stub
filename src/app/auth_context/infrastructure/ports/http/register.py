from fastapi import APIRouter

from app.auth_context.applications.auth import auth_app_impl
from app.auth_context.domains.dto.auth_response import AuthResponseDTO
from app.auth_context.domains.dto.register_request import RegisterRequestDTO
from app.auth_context.domains.errors.auth_errors import UserAlreadyExistsError

router = APIRouter()


@router.post(
    '/register/',
    response_model=AuthResponseDTO,
    status_code=201,
    responses={
        400: {
            'description': UserAlreadyExistsError.message,
            'content': {
                'application/json': {'example': {'status_code': 400, 'errors': [{'message': UserAlreadyExistsError.message}]}}
            },
        }
    },
)
async def auth_register(data: RegisterRequestDTO) -> AuthResponseDTO:
    """Register a new user."""
    return await auth_app_impl.register(data)
