from fastapi import FastAPI

from dealhunterai.apps.api.api import api_router
from dealhunterai.core.settings import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    description="Интеллектуальная платформа поиска выгодных предложений",
)

app.include_router(api_router, prefix="/api/v1")