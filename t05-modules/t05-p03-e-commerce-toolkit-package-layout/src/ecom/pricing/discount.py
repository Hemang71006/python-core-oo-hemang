"""Apply a fractional discount to an e-commerce amount."""

import math


def apply_discount(amount: float, discount_rate: float) -> float:
    """Return the amount after applying a discount rate from zero to one."""
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise TypeError("amount must be a number.")
    if isinstance(discount_rate, bool) or not isinstance(discount_rate, (int, float)):
        raise TypeError("discount_rate must be a number.")

    amount_value = float(amount)
    rate_value = float(discount_rate)
    if not math.isfinite(amount_value) or amount_value < 0:
        raise ValueError("amount must be finite and non-negative.")
    if not math.isfinite(rate_value) or not 0 <= rate_value <= 1:
        raise ValueError("discount_rate must be between 0.0 and 1.0.")
    return round(amount_value * (1 - rate_value), 2)
