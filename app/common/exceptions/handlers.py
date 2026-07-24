"""
Global exception handlers for MeshAI.
"""

from __future__ import annotations

import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.common.exceptions.base import MeshAIException,BadRequestException
from app.common.utils.responses import ErrorDetail, ErrorResponse

logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI) -> None:
    """
    Register all global exception handlers.
    """

    @app.exception_handler(MeshAIException)
    async def meshai_exception_handler(
        request: Request,
        exc: MeshAIException,
    ) -> JSONResponse:
        """
        Handle all MeshAI domain/infrastructure exceptions.
        """

        logger.warning(
            "%s - %s",
            exc.error_code,
            exc.message,
        )

        return JSONResponse(
            status_code=exc.status_code,
            content=ErrorResponse(
            error=ErrorDetail(
                code=exc.error_code,
                message=exc.message,
                details=exc.details,
            )
        ).model_dump()
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError,
    ) -> JSONResponse:
        """
        Handle FastAPI/Pydantic validation errors.
        """

        logger.warning("Validation Error: %s", exc.errors())

        return JSONResponse(
            status_code=422,
            content=ErrorResponse(
    error=ErrorDetail(
        code="VALIDATION_ERROR",
        message="Request validation failed.",
        details=exc.errors(),
    )
).model_dump()
        )

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(
        request: Request,
        exc: Exception,
    ) -> JSONResponse:
        """
        Catch all unexpected exceptions.
        """

        logger.exception("Unhandled Exception")

        return JSONResponse(
            status_code=500,
           content=ErrorResponse(
    error=ErrorDetail(
        code="INTERNAL_SERVER_ERROR",
        message="An unexpected error occurred.",
    )
).model_dump()
        )
    


    @app.exception_handler(BadRequestException)
    async def bad_request_exception_handler(request, exc):
        return JSONResponse(
            status_code=400,
            content={"detail": exc.message},
        )