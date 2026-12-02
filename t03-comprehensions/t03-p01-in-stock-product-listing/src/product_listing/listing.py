"""List in-stock products with uppercase names using a list comprehension."""


def _validate_products(products: list[dict[str, object]]) -> list[tuple[str, int]]:
    """Validate product records and return name-stock pairs.

    Args:
        products: Product records containing ``name`` and ``stock`` keys.

    Returns:
        A list of validated ``(name, stock)`` pairs.

    Raises:
        TypeError: If the input or a stock value has the wrong type.
        ValueError: If a name is empty or a stock value is negative.
    """
    if not isinstance(products, list):
        raise TypeError("products must be a list.")

    validated: list[tuple[str, int]] = []
    for product in products:
        if not isinstance(product, dict):
            raise TypeError("Each product must be a dict.")

        name = product.get("name")
        stock = product.get("stock")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Each product must have a non-empty name.")
        if isinstance(stock, bool) or not isinstance(stock, int):
            raise TypeError("Each product stock must be an int.")
        if stock < 0:
            raise ValueError("Product stock cannot be negative.")

        validated.append((name, stock))

    return validated


def list_in_stock(products: list[dict[str, object]]) -> list[str]:
    """Return uppercase names of products that are in stock.

    Args:
        products: Product records containing ``name`` and ``stock`` keys.

    Returns:
        Uppercase product names whose stock is greater than zero.

    Raises:
        TypeError: If the input or a stock value has the wrong type.
        ValueError: If a name is empty or a stock value is negative.
    """
    validated = _validate_products(products)
    return [name.upper() for name, stock in validated if stock > 0]


def main() -> None:
    """Run the sample input and display the in-stock product names."""
    products: list[dict[str, object]] = [
        {"name": "Laptop", "stock": 5},
        {"name": "Mouse", "stock": 12},
        {"name": "Webcam", "stock": 0},
    ]

    print(list_in_stock(products))


if __name__ == "__main__":
    main()
