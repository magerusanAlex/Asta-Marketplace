import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.db import Base
from app.core.errors import ApiError
from app.modules.identity.models import Address, Store, User
from app.modules.identity.public import (
    current_user,
    get_owned_address,
    get_public_store,
    require_approved_store,
)
from app.modules.identity.security import create_token


@pytest.fixture
def db(monkeypatch):
    monkeypatch.setenv("JWT_SECRET", "doar-pentru-teste-" * 3)
    engine = create_engine("sqlite://")
    tables = [User.__table__, Store.__table__, Address.__table__]
    Base.metadata.create_all(engine, tables=tables)
    with Session(engine) as session:
        session.add(User(id=1, email="a@example.com", password_hash="h", display_name="A"))
        session.add(Store(id=5, owner_id=1, name="Atelier Nord", description="Obiecte"))
        session.add(Address(id=9, user_id=1, recipient="A", city="Ploiesti",
                            line1="Strada 1", phone="0700000000"))
        session.flush()
        yield session
    engine.dispose()


def assert_error(status, code, function, *args):
    with pytest.raises(ApiError) as error:
        function(*args)
    assert (error.value.status_code, error.value.code) == (status, code)


def test_current_user(db):
    assert current_user(db, create_token(1)).id == 1


@pytest.mark.parametrize("token", [None, "gresit"])
def test_current_user_requires_login(db, token):
    assert_error(401, "AUTH_REQUIRED", current_user, db, token)


def test_pending_store_cannot_sell_or_be_seen(db):
    assert_error(403, "STORE_NOT_APPROVED", require_approved_store, db, 1)
    assert_error(404, "STORE_NOT_FOUND", get_public_store, db, 5)


def test_approved_store(db):
    db.get(Store, 5).status = "APPROVED"
    db.flush()
    assert require_approved_store(db, 1).id == 5
    assert get_public_store(db, 5).name == "Atelier Nord"


def test_address_belongs_to_owner(db):
    assert get_owned_address(db, 1, 9).id == 9
    assert_error(404, "ADDRESS_NOT_FOUND", get_owned_address, db, 2, 9)
