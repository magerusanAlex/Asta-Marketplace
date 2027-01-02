"""Interfata pentru conturi si magazine."""

from dataclasses import dataclass
from typing import Annotated

from fastapi import Cookie, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.core.errors import ApiError
from app.modules.identity.models import Address, Store, User
from app.modules.identity.security import read_token

SESSION_COOKIE = "session"


@dataclass(frozen=True)
class PublicStore:
    """Doar datele pe care le poate vedea oricine."""

    id: int
    name: str
    description: str


def current_user(
    db: Annotated[Session, Depends(get_db)],
    token: Annotated[str | None, Cookie(alias=SESSION_COOKIE)] = None,
) -> User:
    user_id = read_token(token) if token else None
    user = db.get(User, user_id) if user_id is not None else None
    if user is None:
        raise ApiError(401, "AUTH_REQUIRED")
    return user


def require_approved_store(db: Session, user_id: int) -> Store:
    store = db.scalar(select(Store).where(Store.owner_id == user_id))
    if store is None or store.status != "APPROVED":
        raise ApiError(403, "STORE_NOT_APPROVED")
    return store


def get_public_store(db: Session, store_id: int) -> PublicStore:
    store = db.get(Store, store_id)
    if store is None or store.status != "APPROVED":
        raise ApiError(404, "STORE_NOT_FOUND")
    return PublicStore(id=store.id, name=store.name, description=store.description)


def get_owned_address(db: Session, user_id: int, address_id: int) -> Address:
    address = db.get(Address, address_id)
    # Acelasi raspuns si pentru adresa altcuiva, ca sa nu aflam ca exista.
    if address is None or address.user_id != user_id:
        raise ApiError(404, "ADDRESS_NOT_FOUND")
    return address
