"""
Application-wide error codes.

These error codes provide a consistent contract between the backend
and API clients.
"""

from enum import StrEnum


class ErrorCode(StrEnum):
    """
    Standard application error codes.
    """

    # ------------------------------------------------------------------
    # Generic Errors
    # ------------------------------------------------------------------
    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"
    UNKNOWN_ERROR = "UNKNOWN_ERROR"

    # ------------------------------------------------------------------
    # Validation Errors
    # ------------------------------------------------------------------
    VALIDATION_ERROR = "VALIDATION_ERROR"
    INVALID_REQUEST = "INVALID_REQUEST"
    INVALID_PROVIDER = "INVALID_PROVIDER"
    INVALID_CREDENTIAL = "INVALID_CREDENTIAL"

    # ------------------------------------------------------------------
    # Authentication Errors
    # ------------------------------------------------------------------
    AUTHENTICATION_ERROR = "AUTHENTICATION_ERROR"
    AUTHENTICATION_FAILED = "AUTHENTICATION_FAILED"
    INVALID_TOKEN = "INVALID_TOKEN"
    TOKEN_EXPIRED = "TOKEN_EXPIRED"

    # ------------------------------------------------------------------
    # Authorization Errors
    # ------------------------------------------------------------------
    AUTHORIZATION_ERROR = "AUTHORIZATION_ERROR"
    PERMISSION_DENIED = "PERMISSION_DENIED"
    RESOURCE_ACCESS_DENIED = "RESOURCE_ACCESS_DENIED"

    # ------------------------------------------------------------------
    # Database Errors
    # ------------------------------------------------------------------
    DATABASE_ERROR = "DATABASE_ERROR"
    DATABASE_UNAVAILABLE = "DATABASE_UNAVAILABLE"
    RECORD_NOT_FOUND = "RECORD_NOT_FOUND"
    DUPLICATE_RECORD = "DUPLICATE_RECORD"

    # ------------------------------------------------------------------
    # Provider Errors
    # ------------------------------------------------------------------
    PROVIDER_ERROR = "PROVIDER_ERROR"
    PROVIDER_NOT_FOUND = "PROVIDER_NOT_FOUND"
    PROVIDER_ALREADY_EXISTS = "PROVIDER_ALREADY_EXISTS"
    PROVIDER_INACTIVE = "PROVIDER_INACTIVE"
    PROVIDER_UNAUTHORIZED = "PROVIDER_UNAUTHORIZED"
    PROVIDER_QUOTA_EXCEEDED = "PROVIDER_QUOTA_EXCEEDED"
    PROVIDER_MANAGEMENT_ERROR = "PROVIDER_MANAGEMENT_ERROR"
    UNSUPPORTED_PROVIDER ="UNSUPPORTED_PROVIDER"

    # ------------------------------------------------------------------
    # External Service Errors
    # ------------------------------------------------------------------
    EXTERNAL_SERVICE_ERROR = "EXTERNAL_SERVICE_ERROR"
    SERVICE_UNAVAILABLE = "SERVICE_UNAVAILABLE"
    EXTERNAL_AUTH_FAILED = "EXTERNAL_AUTH_FAILED"
    RATE_LIMIT_EXCEEDED = "RATE_LIMIT_EXCEEDED"

    # ------------------------------------------------------------------
    # Conversation Errors
    # ------------------------------------------------------------------
    CONVERSATION_ERROR = "CONVERSATION_ERROR"
    CONVERSATION_NOT_FOUND = "CONVERSATION_NOT_FOUND"
    CONVERSATION_ALREADY_ARCHIVED = "CONVERSATION_ALREADY_ARCHIVED"
    CONVERSATION_ALREADY_DELETED = "CONVERSATION_ALREADY_DELETED"


    # ------------------------------------------------------------------
    # User Errors
    # ------------------------------------------------------------------
    USER_ERROR = "USER_ERROR"
    USER_NOT_FOUND = "USER_NOT_FOUND"
    USER_INACTIVE = "USER_INACTIVE"
    USER_ALREADY_EXISTS = "USER_ALREADY_EXISTS"

    # ------------------------------------------------------------------
    # API Key Errors
    # ------------------------------------------------------------------
    API_KEY_ERROR = "API_KEY_ERROR"
    API_KEY_NOT_FOUND = "API_KEY_NOT_FOUND"
    API_KEY_ALREADY_EXISTS = "API_KEY_ALREADY_EXISTS"
    API_KEY_INVALID = "API_KEY_INVALID"
    API_KEY_EXPIRED = "API_KEY_EXPIRED"  
    NO_ACTIVE_API_KEYS = "NO_ACTIVE_API_KEYS"

    # ------------------------------------------------------------------
    # Email Errors
    # ------------------------------------------------------------------
    EMAIL_ERROR = "EMAIL_ERROR"
    EMAIL_ALREADY_EXISTS = "EMAIL_ALREADY_EXISTS"
    EMAIL_NOT_VERIFIED = "EMAIL_NOT_VERIFIED"
    EMAIL_VERIFICATION_FAILED = "EMAIL_VERIFICATION_FAILED"
    EMAIL_VERIFICATION_EXPIRED = "EMAIL_VERIFICATION_EXPIRED"
    