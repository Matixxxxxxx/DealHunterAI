from fastapi import APIRouter, Depends, HTTPException

from dealhunterai.core.dependencies import get_user_service
from dealhunterai.schemas.user import UserCreate, UserRead
from dealhunterai.services.user_service import UserService

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.post("/", response_model=UserRead)
def create_user(
    data: UserCreate,
    service: UserService = Depends(get_user_service),
):
    return service.get_or_create(
        telegram_id=data.telegram_id,
        username=data.username,
        first_name=data.first_name,
    )


@router.get("/{telegram_id}", response_model=UserRead)
def get_user(
    telegram_id: int,
    service: UserService = Depends(get_user_service),
):
    user = service.get_user(telegram_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    return user