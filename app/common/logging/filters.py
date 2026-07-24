"""
Logging filters.
"""

from __future__ import annotations

import logging

from app.common.context.request_context import get_request_context


class RequestContextFilter(logging.Filter):
    """
    Inject request context into every log record.
    """

    def filter(
        self,
        record: logging.LogRecord,
    ) -> bool:

        context = get_request_context()

        record.request_id = context.request_id or "-"

        record.method = context.method or "-"

        record.endpoint = context.endpoint or "-"

        record.duration_ms = (
            context.duration_ms
            if context.duration_ms is not None
            else "-"
        )

        return True