import pytest

from app.modules.identity.transitions import (
    StoreError,
    decide_store,
    request_store,
    resubmit_store,
)

OWNER, ADMIN_ID, OTHER = 1, 2, 3


def assert_code(code, function, *args):
    with pytest.raises(StoreError) as error:
        function(*args)
    assert error.value.code == code


def test_new_request_is_pending():
    assert request_store(None) == "PENDING"


@pytest.mark.parametrize("status", ["PENDING", "APPROVED", "REJECTED"])
def test_only_one_store_per_owner(status):
    assert_code("STORE_ALREADY_EXISTS", request_store, status)


def test_admin_approves():
    result = decide_store("PENDING", "APPROVED", None, ADMIN_ID, "ADMIN", OWNER)
    assert result == ("APPROVED", None)


def test_admin_rejects_with_reason():
    result = decide_store("PENDING", "REJECTED", " Nume neclar ", ADMIN_ID, "ADMIN", OWNER)
    assert result == ("REJECTED", "Nume neclar")


@pytest.mark.parametrize("reason", [None, "", "   "])
def test_rejection_needs_reason(reason):
    assert_code("REASON_REQUIRED", decide_store,
                "PENDING", "REJECTED", reason, ADMIN_ID, "ADMIN", OWNER)


@pytest.mark.parametrize("actor_id, role", [
    (OWNER, "USER"),   # autoaprobare
    (OTHER, "USER"),   # alt user
    (OWNER, "ADMIN"),  # admin pe propriul magazin
])
def test_forbidden_decision(actor_id, role):
    assert_code("FORBIDDEN", decide_store,
                "PENDING", "APPROVED", None, actor_id, role, OWNER)


@pytest.mark.parametrize("status", [None, "APPROVED", "REJECTED"])
def test_only_pending_can_be_decided(status):
    assert_code("INVALID_TRANSITION", decide_store,
                status, "APPROVED", None, ADMIN_ID, "ADMIN", OWNER)


def test_unknown_decision():
    assert_code("INVALID_TRANSITION", decide_store,
                "PENDING", "PENDING", None, ADMIN_ID, "ADMIN", OWNER)


def test_owner_resubmits_rejected():
    assert resubmit_store("REJECTED", OWNER, OWNER) == "PENDING"


def test_other_user_cannot_resubmit():
    assert_code("FORBIDDEN", resubmit_store, "REJECTED", OTHER, OWNER)


@pytest.mark.parametrize("status", [None, "PENDING", "APPROVED"])
def test_only_rejected_can_be_resubmitted(status):
    assert_code("INVALID_TRANSITION", resubmit_store, status, OWNER, OWNER)
