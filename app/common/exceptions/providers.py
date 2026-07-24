"""
Provider management exceptions.
"""

from .base import DomainException
from app.common.utils.error_codes import ErrorCode


class ProviderException(DomainException):
    default_status_code = 400
    default_error_code = ErrorCode.PROVIDER_ERROR


class ProviderNotFoundException(ProviderException):

    default_status_code = 404
    default_error_code = ErrorCode.PROVIDER_NOT_FOUND

    def __init__(self, provider: str):
        super().__init__(
            message=f"Provider '{provider}' was not found."
        )


class ProviderAlreadyExistsException(ProviderException):

    default_status_code = 409
    default_error_code = ErrorCode.PROVIDER_ALREADY_EXISTS

    def __init__(self, provider: str):
        super().__init__(
            message=f"Provider '{provider}' already exists."
        )


class ProviderInactiveException(ProviderException):

    default_status_code = 400
    default_error_code = ErrorCode.PROVIDER_INACTIVE

    def __init__(self, provider: str):
        super().__init__(
            message=f"Provider '{provider}' is inactive."
        )
class UnsupportedProviderError(ProviderException):
    default_status_code = 400
    default_error_code = ErrorCode.PROVIDER_INACTIVE

    def __init__(self, provider: str):
        super().__init__(
            message=f"Provider '{provider}' is not supported."

        )


