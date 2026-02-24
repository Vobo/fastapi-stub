import secrets

from dddesign.structure.domains.value_objects import ValueObject


class ResetToken(ValueObject):
    """Password reset token value object."""

    token: str

    @classmethod
    def generate(cls) -> 'ResetToken':
        """Generate a secure random token."""
        return cls(token=secrets.token_urlsafe(32))
