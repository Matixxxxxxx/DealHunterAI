from pydantic import BaseModel, ConfigDict


class UserCreate(BaseModel):
    telegram_id: int
    username: str | None = None
    first_name: str


class UserRead(BaseModel):
    id: int
    telegram_id: int
    username: str | None
    first_name: str

    model_config = ConfigDict(from_attributes=True)