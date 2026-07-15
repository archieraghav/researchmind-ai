"""ResearchMind AI — FastAPI application entrypoint."""

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.logging import configure_logging, get_logger

configure_logging()
logger = get_logger(__name__)

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Enterprise Multi-Agent Research & Intelligence Platform",
    version="0.1.0",
    debug=settings.app_debug,
)

app.include_router(api_router, prefix=settings.api_v1_prefix)


@app.on_event("startup")
async def on_startup() -> None:
    """Log application startup details."""
    logger.info(
        "Starting %s in %s mode", settings.app_name, settings.app_env
    )


@app.get("/", tags=["Root"])
async def root() -> dict[str, str]:
    """Root endpoint — basic API info."""
    return {
        "message": "Welcome to ResearchMind AI",
        "docs": "/docs",
    }