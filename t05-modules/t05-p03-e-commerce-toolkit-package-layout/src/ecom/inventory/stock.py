"""Check and reserve inventory quantities."""


def _validate_quantity(quantity: int, name: str) -> int:
    """Return a non-negative integer stock quantity."""
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise TypeError(f"{name} must be an integer.")
    if quantity < 0:
        raise ValueError(f"{name} cannot be negative.")
    return quantity


def is_in_stock(available: int, requested: int) -> bool:
    """Return whether enough stock is available for a requested quantity."""
    available_quantity = _validate_quantity(available, "available")
    requested_quantity = _validate_quantity(requested, "requested")
    return available_quantity >= requested_quantity


def reserve_stock(available: int, requested: int) -> int:
    """Return remaining stock or raise if the request cannot be filled."""
    available_quantity = _validate_quantity(available, "available")
    requested_quantity = _validate_quantity(requested, "requested")
    if requested_quantity > available_quantity:
        raise ValueError("requested quantity exceeds available stock.")
    return available_quantity - requested_quantity
