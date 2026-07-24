"""
Database related exceptions.
"""

from .base import DomainException
from app.common.utils.error_codes import ErrorCode


class DatabaseException(DomainException):
    default_status_code = 500
    default_error_code = ErrorCode.DATABASE_ERROR


class RecordNotFoundException(DatabaseException):

    default_status_code = 404
    default_error_code = ErrorCode.RECORD_NOT_FOUND

    def __init__(self, resource: str):
        super().__init__(
            message=f"{resource} not found."
        )


class DuplicateRecordException(DatabaseException):

    default_status_code = 409
    default_error_code = ErrorCode.DUPLICATE_RECORD

    def __init__(self, resource: str):
        super().__init__(
            message=f"{resource} already exists."
        )


class DatabaseConnectionException(DatabaseException):

    default_status_code = 503
    default_error_code = ErrorCode.DATABASE_UNAVAILABLE

    def __init__(self):
        super().__init__(
            message="Database connection is unavailable."
        )