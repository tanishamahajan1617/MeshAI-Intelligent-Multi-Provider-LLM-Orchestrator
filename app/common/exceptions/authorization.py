"""
Authorization related exceptions.
"""

from .base import DomainException
from app.common.utils.error_codes import ErrorCode


class AuthorizationException(DomainException):
    """
    Base authorization exception.
    """

    default_status_code = 403
    default_error_code = ErrorCode.AUTHORIZATION_ERROR


class PermissionDeniedException(AuthorizationException):

    default_error_code = ErrorCode.PERMISSION_DENIED

    def __init__(self) -> None:
        super().__init__(
            message="You do not have permission to perform this action."
        )


class ResourceOwnershipException(AuthorizationException):

    default_error_code = ErrorCode.RESOURCE_ACCESS_DENIED

    def __init__(self) -> None:
        super().__init__(
            message="You do not have permission to access this resource."
        )