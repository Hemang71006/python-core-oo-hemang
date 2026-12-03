"""Expose the e-commerce toolkit's top-level pricing function."""

from collections.abc import Iterable
import math

from .pricing.discount import apply_discount
from .pricing.tax import gst


def calculate_total(
    prices: Iterable[float],
    gst_rate: float = 0.18,
    discount_rate: float = 0.0,
) -> float:
    """Return the discounted price total after adding GST.

    Args:
        prices: Iterable of non-negative product prices.
        gst_rate: Fractional GST rate between ``0.0`` and ``1.0``.
        discount_rate: Fractional discount between ``0.0`` and ``1.0``.

    Returns:
        The final total rounded to two decimal places.
    """
    subtotal = 0.0
    for price in prices:
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("Each price must be a number.")
        price_value = float(price)
        if not math.isfinite(price_value) or price_value < 0:
            raise ValueError("Each price must be finite and non-negative.")
        subtotal += price_value

    discounted_subtotal = apply_discount(subtotal, discount_rate)
    return round(discounted_subtotal + gst(discounted_subtotal, gst_rate), 2)
