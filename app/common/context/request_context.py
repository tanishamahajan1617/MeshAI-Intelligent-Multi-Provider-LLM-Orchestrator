"""
Request context management.

Stores request-scoped data using contextvars so it can be accessed
throughout the request lifecycle without explicitly passing it
between layers.
"""

from __future__ import annotations

from contextvars import ContextVar
from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class RequestContext:
    """
    Request-scoped metadata.
    """

    request_id: Optional[str] = None

    method: Optional[str] = None

    endpoint: Optional[str] = None

    duration_ms: Optional[float] = None

    user_id: Optional[str] = None

    session_id: Optional[str] = None

    provider: Optional[str] = None


_request_context: ContextVar[RequestContext] = ContextVar(
    "request_context",
    default=RequestContext(),
)

def get_request_context() -> RequestContext:
    """
    Return the current request context.
    """
    return _request_context.get()


def set_request_context(context: RequestContext) -> None:
    """
    Store the request context.
    """
    _request_context.set(context)


def clear_request_context() -> None:
    """
    Clear the request context after request completion.
    """
    _request_context.set(RequestContext())