"""Reusable validators for signup form values."""

import re

_EMAIL_PATTERN = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")


def is_valid_email(text: str) -> bool:
    """Return whether text has a basic email address shape."""
    if not isinstance(text, str):
        return False
    return _EMAIL_PATTERN.fullmatch(text.strip()) is not None


def is_strong_password(text: str) -> bool:
    """Return whether text meets the signup password requirements."""
    if not isinstance(text, str) or len(text) < 8:
        return False

    has_uppercase = any(character.isupper() for character in text)
    has_digit = any(character.isdigit() for character in text)
    has_symbol = any(
        not character.isalnum() and not character.isspace() for character in text
    )
    return has_uppercase and has_digit and has_symbol
