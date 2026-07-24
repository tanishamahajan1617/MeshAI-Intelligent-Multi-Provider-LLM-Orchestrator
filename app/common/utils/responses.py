"""
Standard API response models for MeshAI.
"""

from __future__ import annotations

from typing import Any, Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class ErrorDetail(BaseModel):
    """
    Standard error payload.
    """

    code: str = Field(..., description="Application specific error code")
    message: str = Field(..., description="Human readable error message")
    details: Any | None = Field(
        default=None,
        description="Additional error details",
    )


class SuccessResponse(BaseModel, Generic[T]):
    """
    Standard success response.
    """

    success: bool = True
    message: str | None = None
    data: T | None = None


class ErrorResponse(BaseModel):
    """
    Standard error response.
    """

    success: bool = False
    error: ErrorDetail