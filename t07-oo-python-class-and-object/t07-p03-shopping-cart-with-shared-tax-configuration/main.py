"""
Problem: Shopping Cart with Shared Tax Configuration
Author: Hemang
Date: 2026-12-04
"""

import math
from collections.abc import Iterable


class Cart:
    """Store cart items and compute totals using a shared tax rate."""

    TAX_RATE: float = 0.18

    def __init__(self) -> None:
        self.items: list[tuple[str, int | float, int]] = []

    def add_item(self, name: str, price: int | float, qty: int) -> None:
        """Add one validated item to this cart."""
        if not isinstance(name, str):
            raise TypeError("name must be a string.")
        cleaned_name = name.strip()
        if not cleaned_name:
            raise ValueError("name cannot be empty.")
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("price must be a number.")
        if not math.isfinite(price) or price < 0:
            raise ValueError("price must be finite and non-negative.")
        if isinstance(qty, bool) or not isinstance(qty, int):
            raise TypeError("qty must be an integer.")
        if qty <= 0:
            raise ValueError("qty must be positive.")

        # Keep each cart's validated item records in its own list.
        self.items.append((cleaned_name, price, qty))

    @classmethod
    def from_items(
        cls,
        items: Iterable[tuple[str, int | float, int]],
    ) -> "Cart":
        """Build a cart by adding each supplied item through validation."""
        cart = cls()
        for name, price, qty in items:
            cart.add_item(name, price, qty)
        return cart

    @staticmethod
    def format_money(value: int | float) -> str:
        """Format a numeric amount with two decimal places."""
        return f"{value:.2f}"

    @property
    def subtotal(self) -> int | float:
        """Return the sum of item prices before tax."""
        return sum(price * qty for _, price, qty in self.items)

    @property
    def tax(self) -> float:
        """Return tax calculated from the subtotal."""
        return self.subtotal * self.TAX_RATE

    @property
    def total(self) -> float:
        """Return the subtotal plus tax."""
        return self.subtotal + self.tax


def main() -> None:
    """Run the shopping cart example."""
    cart = Cart.from_items([("Pen", 10, 5), ("Notebook", 50, 2)])
    print(cart.subtotal, cart.tax, cart.total)


if __name__ == "__main__":
    main()
