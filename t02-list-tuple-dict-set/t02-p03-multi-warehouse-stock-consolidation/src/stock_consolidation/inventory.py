"""Consolidate stock levels from two warehouses and report low stock."""


def _validate_stock(name: str, stock: dict[str, int]) -> dict[str, int]:
    """Return a validated copy of one warehouse's stock.

    Args:
        name: Warehouse label used in error messages.
        stock: SKU-to-quantity mapping to validate.

    Returns:
        A new dictionary with the same SKUs and quantities.

    Raises:
        TypeError: If the stock is not a dict or a quantity is not an int.
        ValueError: If a SKU is empty or a quantity is negative.
    """
    if not isinstance(stock, dict):
        raise TypeError(f"{name} must be a dict.")

    validated: dict[str, int] = {}
    for sku, quantity in stock.items():
        if not isinstance(sku, str) or not sku.strip():
            raise ValueError(f"{name} has an invalid SKU: {sku!r}")
        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise TypeError(f"{name} quantity for {sku!r} must be an int.")
        if quantity < 0:
            raise ValueError(f"{name} quantity for {sku!r} cannot be negative.")
        validated[sku] = quantity

    return validated


def consolidate_stock(
    warehouse_a: dict[str, int],
    warehouse_b: dict[str, int],
    reorder_level: int,
) -> tuple[dict[str, int], list[str]]:
    """Merge two warehouse stock dictionaries and list low-stock SKUs.

    Quantities for the same SKU are added together. A SKU is included in the
    low-stock list when its merged quantity is less than or equal to
    ``reorder_level``.

    Args:
        warehouse_a: SKU-to-quantity stock for the first warehouse.
        warehouse_b: SKU-to-quantity stock for the second warehouse.
        reorder_level: Quantity at or below which a SKU needs reordering.

    Returns:
        The merged stock dictionary and the sorted low-stock SKU list.

    Raises:
        TypeError: If an input is not a dict or a quantity is not an int.
        ValueError: If a SKU is empty or a quantity is negative.
    """
    stock_a = _validate_stock("warehouse_a", warehouse_a)
    stock_b = _validate_stock("warehouse_b", warehouse_b)

    if isinstance(reorder_level, bool) or not isinstance(reorder_level, int):
        raise TypeError("reorder_level must be an int.")
    if reorder_level < 0:
        raise ValueError("reorder_level cannot be negative.")

    merged = dict(stock_a)
    for sku, quantity in stock_b.items():
        merged[sku] = merged.get(sku, 0) + quantity

    low_stock = sorted(
        sku for sku, quantity in merged.items() if quantity <= reorder_level
    )
    return merged, low_stock


def main() -> None:
    """Run the workbook sample and display the consolidated result."""
    warehouse_a = {"SKU1": 10, "SKU2": 0, "SKU3": 5}
    warehouse_b = {"SKU1": 4, "SKU3": 2, "SKU4": 9}
    reorder_level = 7

    merged, low_stock = consolidate_stock(warehouse_a, warehouse_b, reorder_level)
    print(f"merged = {merged}")
    print(f"low_stock = {low_stock}")


if __name__ == "__main__":
    main()
