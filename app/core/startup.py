"""
Application startup and shutdown tasks.
"""

from __future__ import annotations

from sqlalchemy import text

from app.common.logging import get_logger
from app.database.session import SessionLocal

logger = get_logger(__name__)


async def startup() -> None:
    """
    Execute application startup tasks.
    """

    logger.info("Starting MeshAI...")

    await _check_database()

    logger.info("Application startup completed.")


async def shutdown() -> None:
    """
    Execute application shutdown tasks.
    """

    logger.info("Shutting down MeshAI...")

    logger.info("Application shutdown completed.")


async def _check_database() -> None:
    """
    Verify database connectivity.
    """

    async with SessionLocal() as db:
        await db.execute(text("SELECT 1"))

    logger.info("Database connection established.")