"""
Infrastructure and third-party service exceptions.
"""

from .base import InfrastructureException
from app.common.utils.error_codes import ErrorCode


class ExternalServiceException(InfrastructureException):
    """
    Base exception for external service failures.
    """

    default_status_code = 503
    default_error_code = ErrorCode.EXTERNAL_SERVICE_ERROR


class ExternalServiceUnavailableException(ExternalServiceException):

    default_error_code = ErrorCode.SERVICE_UNAVAILABLE

    def __init__(self, service: str) -> None:
        super().__init__(
            message=f"{service} is currently unavailable.",
            details={"service": service},
        )


class ExternalAuthenticationException(ExternalServiceException):

    default_status_code = 401
    default_error_code = ErrorCode.EXTERNAL_AUTH_FAILED

    def __init__(self, service: str) -> None:
        super().__init__(
            message=f"Authentication failed with {service}.",
            details={"service": service},
        )


class ExternalRateLimitException(ExternalServiceException):

    default_status_code = 429
    default_error_code = ErrorCode.RATE_LIMIT_EXCEEDED

    def __init__(self, service: str) -> None:
        super().__init__(
            message=f"Rate limit exceeded for {service}.",
            details={"service": service},
        )