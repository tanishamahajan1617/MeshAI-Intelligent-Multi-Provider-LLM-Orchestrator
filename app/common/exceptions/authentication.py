"""
Authentication related exceptions.
"""

from .base import DomainException
from app.common.utils.error_codes import ErrorCode


class AuthenticationException(DomainException):
    """
    Base authentication exception.
    """

    default_status_code = 401
    default_error_code = ErrorCode.AUTHENTICATION_ERROR


class InvalidTokenException(AuthenticationException):

    default_error_code = ErrorCode.INVALID_TOKEN

    def __init__(self) -> None:
        super().__init__(
            message="Authentication token is invalid."
        )


class TokenExpiredException(AuthenticationException):

    default_error_code = ErrorCode.TOKEN_EXPIRED

    def __init__(self) -> None:
        super().__init__(
            message="Authentication token has expired."
        )


class AuthenticationFailedException(AuthenticationException):

    default_error_code = ErrorCode.AUTHENTICATION_FAILED

    def __init__(self) -> None:
        super().__init__(
            message="Authentication failed."
        )