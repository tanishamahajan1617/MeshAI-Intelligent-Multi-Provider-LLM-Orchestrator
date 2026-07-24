"""
Base exception hierarchy for MeshAI.

Every custom exception in the application should inherit from one of the
classes defined in this module.
"""

from __future__ import annotations

from typing import Any
from app.common.utils.error_codes import ErrorCode

class MeshAIException(Exception):
    """
    Root exception for the entire MeshAI application.
    """

    default_status_code: int = 500
    default_error_code: ErrorCode = ErrorCode.INTERNAL_SERVER_ERROR

    def __init__(
        self,
        message: str,
        *,
        error_code: ErrorCode | None = None,
        status_code: int | None = None,
        details: Any | None = None,
    ) -> None:
        self.message = message
        self.error_code = error_code or self.default_error_code
        self.status_code = status_code or self.default_status_code
        self.details = details

        super().__init__(message)

    def to_dict(self) -> dict[str, Any]:
        return {
            "message": self.message,
            "code": self.error_code,
            "details": self.details,
        }


class DomainException(MeshAIException):
    """
    Base class for all business/domain exceptions.
    """

    pass


class InfrastructureException(MeshAIException):
    """
    Base class for infrastructure related failures.
    """

    pass
class BadRequestException(DomainException):
    """
    Exception raised for bad requests.
    """
    pass 