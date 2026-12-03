"""Stripe payment provider implementation."""


def charge(amount: float) -> str:
    """Return a confirmation for a Stripe charge."""
    return f"Charged {amount} via stripe"
