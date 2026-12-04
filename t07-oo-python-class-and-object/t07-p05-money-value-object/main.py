"""
Problem: Money Value Object for a Billing System
Author: Hemang
Date: 2026-12-04
"""

from __future__ import annotations

from decimal import Decimal
from types import NotImplementedType


class CurrencyMismatchError(ValueError):
    """Raise when an operation requires matching currency codes."""


class Money:
    """Represent an immutable monetary amount and currency."""

    __slots__ = ("_amount", "_currency")

    _amount: Decimal
    _currency: str

    def __init__(self, amount: Decimal, currency: str) -> None:
        if not isinstance(amount, Decimal):
            raise TypeError("amount must be a Decimal.")
        if not amount.is_finite():
            raise ValueError("amount must be finite.")
        if not isinstance(currency, str):
            raise TypeError("currency must be a string.")
        # Store only uppercase three-letter codes to avoid ambiguous currencies.
        if (
            len(currency) != 3
            or not currency.isascii()
            or not currency.isalpha()
            or not currency.isupper()
        ):
            raise ValueError("currency must be a three-letter uppercase code.")

        object.__setattr__(self, "_amount", amount)
        object.__setattr__(self, "_currency", currency)

    def __setattr__(self, name: str, value: object) -> None:
        raise AttributeError("Money objects are immutable.")

    @property
    def amount(self) -> Decimal:
        """Return the exact decimal amount."""
        return self._amount

    @property
    def currency(self) -> str:
        """Return the currency code."""
        return self._currency

    def __add__(self, other: object) -> Money | NotImplementedType:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise CurrencyMismatchError(
                f"cannot add {self.currency} to {other.currency}"
            )
        return Money(self.amount + other.amount, self.currency)

    def __sub__(self, other: object) -> Money | NotImplementedType:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise CurrencyMismatchError(
                f"cannot subtract {self.currency} from {other.currency}"
            )
        return Money(self.amount - other.amount, self.currency)

    def __mul__(self, multiplier: int) -> Money:
        if isinstance(multiplier, bool) or not isinstance(multiplier, int):
            raise TypeError("Money can only be multiplied by an integer.")
        return Money(self.amount * multiplier, self.currency)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return False
        return self.amount == other.amount and self.currency == other.currency

    def __lt__(self, other: object) -> bool | NotImplementedType:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise CurrencyMismatchError(
                f"cannot compare {self.currency} to {other.currency}"
            )
        return self.amount < other.amount

    def __hash__(self) -> int:
        return hash((self.amount, self.currency))

    def __repr__(self) -> str:
        """Preserve decimal digits, including trailing zeros, in the output."""
        amount_text = format(self.amount, "f")
        return f"Money({amount_text}, {self.currency!r})"


def main() -> None:
    """Run the monetary value object example."""
    amount = Money(Decimal("100.00"), "INR")
    smaller_amount = Money(Decimal("50.50"), "INR")

    print(amount + smaller_amount)
    print(amount * 3)
    print(sorted([amount, smaller_amount]))

    try:
        print(Money(Decimal("1"), "USD") + amount)
    except CurrencyMismatchError as error:
        print(f"{type(error).__name__}: {error}")


if __name__ == "__main__":
    main()
