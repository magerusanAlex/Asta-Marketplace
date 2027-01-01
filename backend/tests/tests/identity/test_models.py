import pytest
from sqlalchemy import create_engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.db import Base
from app.modules.identity.models import Address, Store, User


@pytest.fixture
def db():
    # Baza temporara in memorie, doar pentru test.
    engine = create_engine("sqlite://")
    tables = [User.__table__, Store.__table__, Address.__table__]
    Base.metadata.create_all(engine, tables=tables)
    with Session(engine) as session:
        yield session
    engine.dispose()


def make_user(email="ana@example.com"):
    return User(email=email, password_hash="hash", display_name="Ana")


def test_defaults(db):
    user = make_user()
    db.add(user)
    db.flush()
    store = Store(owner_id=user.id, name="Atelier Nord", description="Obiecte")
    db.add(store)
    db.flush()
    assert user.role == "USER"
    assert store.status == "PENDING"


def test_duplicate_email(db):
    db.add_all([make_user("ana@example.com"), make_user(" ANA@example.com ")])
    with pytest.raises(IntegrityError):
        db.flush()


def test_one_store_per_owner(db):
    user = make_user()
    db.add(user)
    db.flush()
    db.add_all([Store(owner_id=user.id, name=n, description="x") for n in ("A", "B")])
    with pytest.raises(IntegrityError):
        db.flush()
