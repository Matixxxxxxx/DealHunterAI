from fastapi import APIRouter

from dealhunterai.core.settings import settings

router = APIRouter(tags=["System"])


@router.get("/health")
async def health():
    return {
        "status": "ok",
        "application": settings.app_name,
        "version": settings.app_version,
        "environment": "development",
    }


@router.get("/")
async def root():
    return {
        "project": settings.app_name,
        "status": "running",
        "version": settings.app_version,
    }