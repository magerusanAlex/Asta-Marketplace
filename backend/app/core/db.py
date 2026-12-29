from collections.abc import Iterator
from functools import lru_cache

from sqlalchemy import Engine, create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import DeclarativeBase, Session

from app.core.config import Settings
from app.core.errors import ApiError


class Base(DeclarativeBase):
    pass


@lru_cache
def get_engine() -> Engine:
    return create_engine(
        Settings().database_url,
        pool_pre_ping=True,
        pool_timeout=3,
        connect_args={"connect_timeout": 3, "options": "-c timezone=UTC"},
    )


def get_db() -> Iterator[Session]:
    # Inchiderea sesiunii anuleaza modificarile ramase fara commit.
    with Session(get_engine()) as db:
        yield db


def check_database(db: Session) -> None:
    try:
        result = db.scalar(text("SELECT 1"))
    except SQLAlchemyError as exc:
        raise ApiError(503, "SERVICE_UNAVAILABLE") from exc
    if result != 1:
        raise ApiError(503, "SERVICE_UNAVAILABLE")
