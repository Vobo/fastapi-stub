from pydantic import EmailStr

from dddesign.structure.applications import Application

from app.auth_context.infrastructure.adapters.external.email_adapter import (
    EmailAdapterInterface,
    console_email_adapter_impl,
)


class EmailApp(Application):
    """Subordinate application for email sending operations."""

    email_adapter: EmailAdapterInterface = console_email_adapter_impl

    async def send_welcome_email(self, email: EmailStr) -> None:
        """Send welcome email to newly registered user."""
        await self.email_adapter.send_welcome_email(email=email)

    async def send_password_reset_email(self, email: EmailStr, reset_token: str) -> None:
        """Send password reset email with token to user."""
        await self.email_adapter.send_password_reset_email(email=email, reset_token=reset_token)


email_app_impl = EmailApp()
