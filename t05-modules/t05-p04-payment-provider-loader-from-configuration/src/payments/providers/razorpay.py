"""Razorpay payment provider implementation."""


def charge(amount: float) -> str:
    """Return a confirmation for a Razorpay charge."""
    return f"Charged {amount} via razorpay"
