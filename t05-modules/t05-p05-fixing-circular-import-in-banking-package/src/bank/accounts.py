"""Account operations using shared types instead of transaction imports."""

from dataclasses import dataclass
import math

from .types import AccountId, TransactionRecord


@dataclass
class Account:
    """Represent a bank account that can apply its transaction records."""

    account_id: AccountId
    balance: float = 0.0

    def apply_transaction(self, transaction: TransactionRecord) -> float:
        """Apply a matching positive transaction and return the new balance."""
        if transaction["account_id"] != self.account_id:
            raise ValueError("transaction account does not match this account.")

        amount = transaction["amount"]
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("transaction amount must be finite and positive.")

        self.balance += amount
        return self.balance
