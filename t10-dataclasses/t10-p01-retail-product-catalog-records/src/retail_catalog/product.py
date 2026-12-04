"""
Problem: Retail Product Catalog Records
Author: Hemang
Date: 04-12-2026

Model immutable retail products with a frozen dataclass and sort them by price.
"""

from dataclasses import FrozenInstanceError, dataclass


@dataclass(frozen=True)
class Product:
    """Represent an immutable retail product record."""

    sku: str
    name: str
    price: float


def main() -> None:
    """Run the retail product catalog example."""
    items = [
        Product("P3", "Mouse", 499),
        Product("P1", "Keyboard", 1299),
        Product("P2", "Cable", 99),
    ]

    print([product.name for product in sorted(items, key=lambda p: p.price)])

    # A frozen dataclass blocks field changes; setattr triggers the same guard.
    try:
        setattr(items[0], "price", 1)
    except FrozenInstanceError as error:
        print(f"FrozenInstanceError: {error}")


if __name__ == "__main__":
    main()
