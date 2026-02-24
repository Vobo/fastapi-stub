from abc import abstractmethod

from pydantic import EmailStr

from dddesign.structure.infrastructure.adapters.external import ExternalAdapter


class EmailAdapterInterface(ExternalAdapter):
    """Interface for email sending adapters."""

    @abstractmethod
    async def send_welcome_email(self, email: EmailStr) -> None:
        """Send welcome email to user."""
        ...

    @abstractmethod
    async def send_password_reset_email(self, email: EmailStr, reset_token: str) -> None:
        """Send password reset email with token to user."""
        ...


class ConsoleEmailAdapter(EmailAdapterInterface):
    """Email adapter that prints to console (for development/testing)."""

    async def send_welcome_email(self, email: EmailStr) -> None:
        """Send welcome email to user."""
        print(f'[EMAIL] Sending welcome email to {email}')

    async def send_password_reset_email(self, email: EmailStr, reset_token: str) -> None:
        """Send password reset email with token to user."""
        # TODO: In production, integrate with email service (SendGrid, AWS SES, etc.)
        # Example: https://yourapp.com/reset-password?token={reset_token}
        print(f'[EMAIL] Sending password reset email to {email} with token: {reset_token}')


console_email_adapter_impl = ConsoleEmailAdapter()
