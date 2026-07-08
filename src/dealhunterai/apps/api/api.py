from fastapi import APIRouter

from dealhunterai.apps.api.routers.health import router as health_router
from dealhunterai.apps.api.routers.users import router as users_router

api_router = APIRouter()

api_router.include_router(health_router)
api_router.include_router(users_router)