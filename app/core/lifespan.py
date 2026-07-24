"""
FastAPI lifespan management.
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.startup import shutdown, startup

@asynccontextmanager
async def lifespan(app: FastAPI):
    await startup()
    yield
    await shutdown()