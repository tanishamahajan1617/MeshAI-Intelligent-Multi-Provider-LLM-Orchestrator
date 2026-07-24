"""
Validation related exceptions.
"""

from .base import DomainException
from app.common.utils.error_codes import ErrorCode


class ValidationException(DomainException):
    """
    Base class for validation errors.
    """

    default_status_code = 400
    default_error_code = ErrorCode.VALIDATION_ERROR


class InvalidRequestException(ValidationException):
    """
    Raised when the incoming request is invalid.
    """

    default_error_code = ErrorCode.INVALID_REQUEST

    def __init__(self, message: str = "Invalid request.") -> None:
        super().__init__(message=message)


class InvalidProviderException(ValidationException):
    """
    Raised when an unsupported provider is supplied.
    """

    default_error_code = ErrorCode.INVALID_PROVIDER

    def __init__(self, provider: str) -> None:
        super().__init__(
            message=f"'{provider}' is not a supported provider.",
            details={"provider": provider},
        )


class InvalidCredentialException(ValidationException):
    """
    Raised when provider credentials are invalid.
    """

    default_error_code = ErrorCode.INVALID_CREDENTIAL

    def __init__(self, provider: str) -> None:
        super().__init__(
            message=f"Invalid credentials for provider '{provider}'.",
            details={"provider": provider},
        )