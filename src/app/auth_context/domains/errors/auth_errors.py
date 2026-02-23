from dddesign.structure.domains.errors import BaseError


class UserAlreadyExistsError(BaseError):
    """Raised when trying to register a user with an email that already exists."""

    status_code: int = 400
    message: str = 'User with this email already exists'


class InvalidCredentialsError(BaseError):
    """Raised when login credentials are invalid."""

    status_code: int = 401
    message: str = 'Invalid email or password'


class UserNotFoundError(BaseError):
    """Raised when user is not found."""

    status_code: int = 404
    message: str = 'User not found'
