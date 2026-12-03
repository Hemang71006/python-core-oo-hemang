"""Calculate GST for e-commerce prices."""

import math


def gst(amount: float, rate: float = 0.18) -> float:
    """Return GST for a non-negative amount and fractional rate."""
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise TypeError("amount must be a number.")
    if isinstance(rate, bool) or not isinstance(rate, (int, float)):
        raise TypeError("rate must be a number.")

    amount_value = float(amount)
    rate_value = float(rate)
    if not math.isfinite(amount_value) or amount_value < 0:
        raise ValueError("amount must be finite and non-negative.")
    if not math.isfinite(rate_value) or not 0 <= rate_value <= 1:
        raise ValueError("rate must be between 0.0 and 1.0.")
    return round(amount_value * rate_value, 2)
