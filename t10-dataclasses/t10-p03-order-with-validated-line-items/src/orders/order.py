"""
Problem: Order with Validated Line Items
Author: Hemang
Date: 04-12-2026

Model orders whose line items validate quantity and price and expose a total.
"""

from dataclasses import dataclass


@dataclass
class LineItem:
    """Represent a single order line with a validated quantity and price."""

    sku: str
    qty: int
    unit_price: float

    def __post_init__(self) -> None:
        """Validate the quantity and price right after creation."""
        if self.qty <= 0:
            raise ValueError(f"qty must be positive for sku {self.sku}")
        if self.unit_price < 0:
            raise ValueError(f"unit_price must be non-negative for sku {self.sku}")


@dataclass
class Order:
    """Represent an order built from validated line items."""

    order_id: str
    items: list[LineItem]

    @property
    def total(self) -> float:
        """Return the order total calculated from all line items."""
        return sum((item.qty * item.unit_price for item in self.items), 0.0)


def main() -> None:
    """Run the order validation example."""
    order = Order(
        "O1",
        [
            LineItem("P1", 2, 499.0),
            LineItem("P2", 1, 150.0),
        ],
    )

    print(order.total)

    # A non-positive quantity is rejected when the line item is created.
    try:
        Order("O2", [LineItem("P2", 0, 150.0)])
    except ValueError as error:
        print(f"ValueError: {error}")

    # A negative unit price is rejected as well.
    try:
        LineItem("P3", 1, -10.0)
    except ValueError as error:
        print(f"ValueError: {error}")


if __name__ == "__main__":
    main()
