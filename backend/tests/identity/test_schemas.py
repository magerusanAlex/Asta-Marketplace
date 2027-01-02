import pytest
from pydantic import ValidationError

from app.modules.identity.schemas import RegisterIn

VALID = {"email": " Ana@Example.com ", "password": "parola-123", "display_name": "Ana"}


def test_email_is_normalized():
    assert RegisterIn(**VALID).email == "ana@example.com"


@pytest.mark.parametrize("change", [
    {"email": "fara-arond"},
    {"password": "scurta"},
    {"display_name": "   "},
    {"role": "ADMIN"},
])
def test_invalid_register(change):
    with pytest.raises(ValidationError):
        RegisterIn(**{**VALID, **change})
