"""Bank account example using a type-only transaction import."""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .transactions import Transaction


@dataclass
class Account:
    """Account that applies transactions without importing them at runtime."""

    account_id: str
    balance: float = 0.0

    def apply_transaction(self, transaction: Transaction) -> float:
        """Apply a transaction belonging to this account."""
        if transaction.account is not self:
            raise ValueError("transaction account does not match this account.")
        if not math.isfinite(transaction.amount) or transaction.amount <= 0:
            raise ValueError("transaction amount must be finite and positive.")
        self.balance += transaction.amount
        return self.balance
