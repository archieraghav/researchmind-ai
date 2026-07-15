"""Health check endpoint for liveness/readiness probes."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/health", tags=["Health"])
async def health_check() -> dict[str, str]:
    """Return service liveness status.

    Used by Docker healthchecks and monitoring tools.
    """
    return {"status": "ok", "service": "ResearchMind AI"}