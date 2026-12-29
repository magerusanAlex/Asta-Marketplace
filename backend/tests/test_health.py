from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.core import db
from app.main import app


@pytest.fixture
def isolated_engine(monkeypatch):
    # TestClient ruleaza ruta in alt fir. Baza in memorie ramane aceeasi in test.
    engine = create_engine(
        "sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False}
    )
    monkeypatch.setattr(db, "get_engine", lambda: engine)
    yield engine
    engine.dispose()


def test_health_checks_sql(isolated_engine):
    with TestClient(app) as client:
        response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_hides_database_error():
    session = Mock(spec=Session)
    session.scalar.side_effect = OperationalError("SELECT 1", {}, Exception("db error"))
    app.dependency_overrides[db.get_db] = lambda: session
    try:
        with TestClient(app) as client:
            response = client.get("/api/health")
    finally:
        del app.dependency_overrides[db.get_db]

    assert str(session.scalar.call_args.args[0]) == "SELECT 1"
    assert response.status_code == 503
    assert response.json() == {"code": "SERVICE_UNAVAILABLE"}


def test_session_does_not_commit_implicitly(isolated_engine):
    with isolated_engine.begin() as connection:
        connection.execute(text("CREATE TABLE probe (id INTEGER)"))

    for session in db.get_db():
        session.execute(text("INSERT INTO probe VALUES (1)"))
        assert session.scalar(text("SELECT count(*) FROM probe")) == 1

    with isolated_engine.connect() as connection:
        assert connection.scalar(text("SELECT count(*) FROM probe")) == 0
