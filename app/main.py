from fastapi import FastAPI

from app.api.v1.router import api_router
from app.common.exceptions.handlers import register_exception_handlers
from app.core.lifespan import lifespan
from app.middleware import register_middlewares

app = FastAPI(
    title="MeshAI",
    version="0.1.0",
    lifespan=lifespan,
)

register_exception_handlers(app)
register_middlewares(app)

# Register all API v1 routes
app.include_router(api_router)


@app.get("/health")
async def health() -> dict[str, str]:
    return {
        "status": "healthy",
    }