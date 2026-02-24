from fastapi import APIRouter

from app.auth_context.applications.auth import auth_app_impl
from app.auth_context.domains.dto.auth_response import AuthResponseDTO
from app.auth_context.domains.dto.login_request import LoginRequestDTO
from app.auth_context.domains.errors.auth_errors import InvalidCredentialsError

router = APIRouter()


@router.post(
    '/login/',
    response_model=AuthResponseDTO,
    responses={
        401: {
            'description': InvalidCredentialsError.message,
            'content': {
                'application/json': {'example': {'status_code': 401, 'errors': [{'message': InvalidCredentialsError.message}]}}
            },
        }
    },
)
async def auth_login(data: LoginRequestDTO) -> AuthResponseDTO:
    """Login a user and return JWT token."""
    return await auth_app_impl.login(data)
