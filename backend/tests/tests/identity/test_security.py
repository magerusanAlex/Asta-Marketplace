from datetime import datetime, timedelta, timezone

import pytest

from app.modules.identity.security import (
    create_token,
    hash_password,
    read_token,
    verify_password,
)


@pytest.fixture(autouse=True)
def secret(monkeypatch):
    monkeypatch.setenv("JWT_SECRET", "doar-pentru-teste-" * 3)


def test_password_is_not_stored_in_clear():
    password_hash = hash_password("parola-mea-123")
    assert "parola-mea-123" not in password_hash
    assert verify_password("parola-mea-123", password_hash)
    assert not verify_password("alta-parola", password_hash)


def test_invalid_hash_is_rejected():
    assert not verify_password("parola", "nu-este-un-hash")


def test_token_round_trip():
    assert read_token(create_token(7)) == 7


def test_expired_token_is_rejected():
    old = datetime.now(timezone.utc) - timedelta(days=1)
    assert read_token(create_token(7, now=old)) is None


def test_token_signed_with_another_secret_is_rejected(monkeypatch):
    token = create_token(7)
    monkeypatch.setenv("JWT_SECRET", "alt-secret-pentru-test-" * 2)
    assert read_token(token) is None


def test_short_secret_is_refused(monkeypatch):
    monkeypatch.setenv("JWT_SECRET", "scurt")
    with pytest.raises(RuntimeError):
        create_token(7)
