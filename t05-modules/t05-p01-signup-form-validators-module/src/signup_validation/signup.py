"""Combine reusable validators to check signup details."""

from typing import TypedDict

from .validators import is_strong_password, is_valid_email


class SignupResult(TypedDict):
    """Structured result returned by the signup validation function."""

    ok: bool
    errors: list[str]


def signup(email: str, password: str) -> SignupResult:
    """Validate signup details and return status with any error codes."""
    errors: list[str] = []
    if not is_valid_email(email):
        errors.append("invalid_email")
    if not is_strong_password(password):
        errors.append("weak_password")
    return {"ok": not errors, "errors": errors}
