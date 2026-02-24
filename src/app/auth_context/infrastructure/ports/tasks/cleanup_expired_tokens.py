from datetime import timedelta

import dramatiq

from ddutils.convertors import convert_timedelta_to_milliseconds

from share.dramatiq.decorators.cron_decorator import cron

from app.auth_context.applications.auth import auth_app_impl


@cron('0 * * * *')  # every hour at minute 0
@dramatiq.actor(
    queue_name='auth_context',
    priority=0,
    max_retries=3,
    min_backoff=convert_timedelta_to_milliseconds(timedelta(minutes=1)),
    max_backoff=convert_timedelta_to_milliseconds(timedelta(minutes=5)),
    max_age=convert_timedelta_to_milliseconds(timedelta(hours=1)),
    time_limit=convert_timedelta_to_milliseconds(timedelta(minutes=10)),
)
async def auth_cleanup_expired_tokens_periodic_task() -> None:
    """Clean up expired password reset tokens."""
    deleted_count = await auth_app_impl.cleanup_expired_tokens()
    print(f'Cleaned up {deleted_count} expired password reset tokens')
