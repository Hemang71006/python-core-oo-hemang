"""
Problem: Airline Dynamic Pricing Strategies
Author: Hemang
Date: 04-12-2026
"""

import math
from abc import ABC, abstractmethod
from typing import Iterable, Mapping


class PricingStrategy(ABC):
    """Define one pricing rule that may adjust an amount."""

    @abstractmethod
    def apply(self, amount: float, context: Mapping[str, object]) -> float:
        """Return the adjusted amount, or the same amount when skipped."""
        raise NotImplementedError


def _days_to_departure(context: Mapping[str, object]) -> int:
    """Read and validate the number of days until departure."""
    value = context.get("days_to_departure")
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError("context['days_to_departure'] must be an integer.")
    if value < 0:
        raise ValueError("days_to_departure cannot be negative.")
    return value


def _tier(context: Mapping[str, object]) -> str:
    """Read and validate the customer's loyalty tier."""
    value = context.get("tier")
    if not isinstance(value, str) or not value.strip():
        raise ValueError("context['tier'] must be a non-empty string.")
    return value.strip()


class LastMinute(PricingStrategy):
    """Add a surcharge when departure is within a week."""

    SURCHARGE: float = 1.40
    WINDOW_DAYS: int = 7

    def apply(self, amount: float, context: Mapping[str, object]) -> float:
        """Apply the surcharge only for departures within seven days."""
        if _days_to_departure(context) <= self.WINDOW_DAYS:
            return amount * self.SURCHARGE
        return amount


class EarlyBird(PricingStrategy):
    """Discount fares booked at least two months ahead."""

    DISCOUNT: float = 0.85
    WINDOW_DAYS: int = 60

    def apply(self, amount: float, context: Mapping[str, object]) -> float:
        """Apply the discount only when departure is more than 60 days away."""
        if _days_to_departure(context) > self.WINDOW_DAYS:
            return amount * self.DISCOUNT
        return amount


class Loyalty(PricingStrategy):
    """Discount fares for Gold-tier customers."""

    DISCOUNT: float = 0.95
    TIER: str = "Gold"

    def apply(self, amount: float, context: Mapping[str, object]) -> float:
        """Apply the discount only to Gold-tier customers."""
        if _tier(context).lower() == self.TIER.lower():
            return amount * self.DISCOUNT
        return amount


def price(
    base: float,
    context: Mapping[str, object],
    strategies: Iterable[PricingStrategy],
) -> float:
    """Apply the supplied strategies in order and return the final price."""
    if isinstance(base, bool) or not isinstance(base, (int, float)):
        raise TypeError("base must be a number.")
    if not math.isfinite(base) or base <= 0:
        raise ValueError("base must be finite and positive.")

    # Validate the context once so every strategy receives usable values.
    _days_to_departure(context)
    _tier(context)

    current = float(base)
    for strategy in strategies:
        # Each strategy decides whether it applies to the current context.
        current = strategy.apply(current, context)

    return current


def main() -> None:
    """Run the airline pricing example."""
    context: Mapping[str, object] = {
        "days_to_departure": 3,
        "tier": "Gold",
    }

    result = price(
        5000,
        context=context,
        strategies=[EarlyBird(), LastMinute(), Loyalty()],
    )

    print(result)


if __name__ == "__main__":
    main()
