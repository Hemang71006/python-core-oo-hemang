"""
Problem: Savings Account Basics
Author: Hemang
Date: 2026-12-04
"""

import math


class Account:
    """Represent a savings account with validated balance operations."""

    def __init__(self, owner: str, balance: int | float) -> None:
        if not isinstance(owner, str):
            raise TypeError("owner must be a string.")
        if not owner.strip():
            raise ValueError("owner cannot be empty.")
        self.owner = owner.strip()
        self._balance = self._validate_amount(balance, "balance", allow_zero=True)

    @staticmethod
    def _validate_amount(
        amount: int | float,
        label: str,
        *,
        allow_zero: bool = False,
    ) -> int | float:
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError(f"{label} must be a number.")
        if not math.isfinite(amount):
            raise ValueError(f"{label} must be finite.")
        if amount < 0 or (not allow_zero and amount == 0):
            qualifier = "non-negative" if allow_zero else "positive"
            raise ValueError(f"{label} must be {qualifier}.")
        return amount

    @property
    def balance(self) -> int | float:
        """Return the current balance without allowing direct assignment."""
        return self._balance

    def deposit(self, amount: int | float) -> None:
        """Add a positive amount to the account."""
        validated_amount = self._validate_amount(amount, "amount")

        # Change the account state only after the amount has been validated.
        self._balance += validated_amount

    def withdraw(self, amount: int | float) -> None:
        """Remove a positive amount when sufficient funds are available."""
        validated_amount = self._validate_amount(amount, "amount")
        if validated_amount > self._balance:
            raise ValueError("Insufficient balance")

        self._balance -= validated_amount


def main() -> None:
    """Run the savings account example."""
    account = Account("Asha", 1000)
    account.deposit(500)
    account.withdraw(200)
    print(f"Balance: {account.balance}")

    try:
        account.withdraw(5000)
    except ValueError as error:
        print(f"ValueError: {error}")


if __name__ == "__main__":
    main()
