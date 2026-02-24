from fastapi import APIRouter

from app.auth_context.infrastructure.ports.http import (
    login_router,
    password_reset_confirm_router,
    password_reset_request_router,
    register_router,
)
from app.probe_context.infrastructure.urls import router as probe_router

router = APIRouter(prefix='/api/v1')
router.include_router(probe_router, prefix='/probe', tags=['Probe'])
router.include_router(register_router, prefix='/auth', tags=['Auth'])
router.include_router(login_router, prefix='/auth', tags=['Auth'])
router.include_router(password_reset_request_router, prefix='/auth', tags=['Auth'])
router.include_router(password_reset_confirm_router, prefix='/auth', tags=['Auth'])
