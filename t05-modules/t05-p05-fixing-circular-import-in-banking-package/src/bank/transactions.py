"""Create transaction records using types shared with the account module."""

import math

from .types import AccountId, TransactionRecord


def create_transaction(account_id: AccountId, amount: float) -> TransactionRecord:
    """Create a validated transaction record for an account."""
    if not isinstance(account_id, str) or not account_id:
        raise ValueError("account_id must be a non-empty string.")
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise TypeError("amount must be a number.")

    amount_value = float(amount)
    if not math.isfinite(amount_value) or amount_value <= 0:
        raise ValueError("amount must be finite and positive.")
    return {"account_id": account_id, "amount": amount_value}
