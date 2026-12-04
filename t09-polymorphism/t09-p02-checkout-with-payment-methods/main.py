"""
Problem: Checkout with Card, UPI and Wallet
Author: Hemang
Date: 04-12-2026
"""

import math
from typing import Iterable, Protocol


class Payable(Protocol):
    """Describe the only behavior checkout() needs from a payment method."""

    def pay(self, amount: float) -> str:
        """Pay the amount and return a receipt line."""
        ...


def _validated_amount(amount: float) -> float:
    """Validate that a payment amount is finite and positive."""
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise TypeError("amount must be a number.")
    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("amount must be finite and positive.")
    return float(amount)


class CardPayment:
    """Charge a card and keep only the last four digits for display."""

    FEE_PCT: float = 2.0

    def __init__(self, card_number: str) -> None:
        if not isinstance(card_number, str):
            raise TypeError("card_number must be a string.")
        digits = card_number.replace(" ", "").replace("-", "")
        if not digits.isdigit() or len(digits) < 4:
            raise ValueError("card number must contain at least four digits.")

        self._last_four = digits[-4:]

    def pay(self, amount: float) -> str:
        """Charge the amount plus the card fee and describe the result."""
        amount = _validated_amount(amount)
        fee = amount * self.FEE_PCT / 100
        return f"Card ****{self._last_four} charged {amount:.2f} (fee {fee:.2f})"


class UpiPayment:
    """Pay through a UPI ID without any transaction fee."""

    def __init__(self, upi_id: str) -> None:
        if not isinstance(upi_id, str):
            raise TypeError("upi_id must be a string.")
        if upi_id.count("@") != 1 or upi_id.startswith("@") or upi_id.endswith("@"):
            raise ValueError("upi_id must look like name@bank.")

        self._upi_id = upi_id

    def pay(self, amount: float) -> str:
        """Pay the amount with no fee and describe the result."""
        amount = _validated_amount(amount)
        return f"UPI {self._upi_id} paid {amount:.2f} (fee 0.00)"


class WalletPayment:
    """Deduct a payment from a wallet balance."""

    def __init__(self, balance: float) -> None:
        if isinstance(balance, bool) or not isinstance(balance, (int, float)):
            raise TypeError("balance must be a number.")
        if not math.isfinite(balance) or balance < 0:
            raise ValueError("balance must be finite and non-negative.")

        self._balance = float(balance)

    @property
    def balance(self) -> float:
        """Return the remaining wallet balance."""
        return self._balance

    def pay(self, amount: float) -> str:
        """Deduct the amount and describe the remaining balance."""
        amount = _validated_amount(amount)
        if amount > self._balance:
            raise ValueError(
                f"insufficient wallet balance: {self._balance:.2f} available"
            )

        self._balance -= amount
        return f"Wallet debited {amount:.2f} (balance left {self._balance:.2f})"


def checkout(methods: Iterable[Payable], amount: float) -> list[str]:
    """Pay with every method and collect the receipt lines."""
    payment = _validated_amount(amount)

    # Duck typing: checkout only relies on pay(), never on the concrete class.
    return [method.pay(payment) for method in methods]


def main() -> None:
    """Run the multi-method checkout example."""
    methods: list[Payable] = [
        CardPayment("1234"),
        UpiPayment("asha@upi"),
        WalletPayment(balance=700),
    ]

    results = checkout(methods, 500)

    print("[")
    for index, result in enumerate(results):
        comma = "," if index < len(results) - 1 else ""
        print(f"    {result!r}{comma}")
    print("]")


if __name__ == "__main__":
    main()
