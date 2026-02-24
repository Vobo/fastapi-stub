from datetime import timedelta

from pydantic import EmailStr

import dramatiq

from ddutils.convertors import convert_timedelta_to_milliseconds

from app.auth_context.applications.email import email_app_impl


@dramatiq.actor(
    queue_name='auth_context',
    priority=0,
    max_retries=3,
    min_backoff=convert_timedelta_to_milliseconds(timedelta(seconds=30)),
    max_backoff=convert_timedelta_to_milliseconds(timedelta(minutes=2)),
    max_age=convert_timedelta_to_milliseconds(timedelta(hours=1)),
    time_limit=convert_timedelta_to_milliseconds(timedelta(minutes=1)),
)
async def auth_send_password_reset_email_task(email: EmailStr, reset_token: str) -> None:
    """Send password reset email to user."""
    await email_app_impl.send_password_reset_email(email=email, reset_token=reset_token)
