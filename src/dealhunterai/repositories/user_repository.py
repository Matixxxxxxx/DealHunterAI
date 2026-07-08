from sqlalchemy import select
from sqlalchemy.orm import Session

from dealhunterai.infrastructure.database.models.user import User
from dealhunterai.repositories.base import BaseRepository


class UserRepository(BaseRepository):

    def __init__(self, session: Session):
        super().__init__(session)

    def get_by_telegram_id(
        self,
        telegram_id: int,
    ) -> User | None:

        stmt = select(User).where(
            User.telegram_id == telegram_id
        )

        return self.session.scalar(stmt)

    def create(
        self,
        telegram_id: int,
        username: str | None,
        first_name: str,
    ) -> User:

        user = User(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
        )

        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)

        return user