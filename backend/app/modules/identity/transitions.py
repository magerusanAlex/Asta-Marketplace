"""Regulile pentru starea unui magazin, fara baza de date si fara HTTP."""

PENDING = "PENDING"
APPROVED = "APPROVED"
REJECTED = "REJECTED"
ADMIN = "ADMIN"


class StoreError(Exception):
    """Eroare de domeniu. Interfata va traduce codul."""

    def __init__(self, code):
        super().__init__(code)
        self.code = code


def request_store(current_status):
    """Cerere noua. current_status este None daca userul nu are magazin."""
    if current_status is not None:
        raise StoreError("STORE_ALREADY_EXISTS")
    return PENDING


def decide_store(current_status, decision, reason, actor_id, actor_role, owner_id):
    """Intoarce (stare_noua, motiv) dupa decizia adminului."""
    if actor_role != ADMIN or actor_id == owner_id:
        raise StoreError("FORBIDDEN")
    if current_status != PENDING or decision not in (APPROVED, REJECTED):
        raise StoreError("INVALID_TRANSITION")
    if decision == APPROVED:
        return APPROVED, None

    clean_reason = (reason or "").strip()
    if not clean_reason:
        raise StoreError("REASON_REQUIRED")
    return REJECTED, clean_reason


def resubmit_store(current_status, actor_id, owner_id):
    """Proprietarul retrimite o cerere respinsa."""
    if actor_id != owner_id:
        raise StoreError("FORBIDDEN")
    if current_status != REJECTED:
        raise StoreError("INVALID_TRANSITION")
    return PENDING
