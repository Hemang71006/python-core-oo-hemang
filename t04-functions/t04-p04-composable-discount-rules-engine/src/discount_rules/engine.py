"""Compose reusable discount rules with first-class functions and closures."""

import math
from collections.abc import Callable, Sequence

Rule = Callable[[float], float]


def _validate_number(value: float, name: str) -> float:
    """Validate and return a finite number.

    Args:
        value: Numeric value supplied by the caller.
        name: Parameter name used in error messages.

    Returns:
        The value as a float.

    Raises:
        TypeError: If the value is not a number.
        ValueError: If the value is not finite.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number.")

    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite.")
    return number


def _validate_price(value: float, name: str = "price") -> float:
    """Validate and return a finite non-negative price.

    Args:
        value: Price or discount value.
        name: Parameter name used in error messages.

    Returns:
        The value as a non-negative float.

    Raises:
        TypeError: If the value is not a number.
        ValueError: If the value is not finite or is negative.
    """
    number = _validate_number(value, name)
    if number < 0:
        raise ValueError(f"{name} cannot be negative.")
    return number


def percent_off(pct: float) -> Rule:
    """Create a rule that reduces a price by a percentage.

    Args:
        pct: Percentage to remove, from ``0`` to ``100``.

    Returns:
        A rule that applies the percentage discount.

    Raises:
        TypeError: If ``pct`` is not a number.
        ValueError: If ``pct`` is outside the range ``0`` to ``100``.
    """
    percentage = _validate_price(pct, "pct")
    if percentage > 100:
        raise ValueError("pct must be between 0 and 100.")

    def apply(price: float) -> float:
        value = _validate_price(price)
        return value * (1 - percentage / 100)

    return apply


def flat_off(amount: float) -> Rule:
    """Create a rule that subtracts a fixed amount from a price.

    Args:
        amount: Fixed amount to subtract.

    Returns:
        A rule that applies the flat discount without going below zero.

    Raises:
        TypeError: If ``amount`` is not a number.
        ValueError: If ``amount`` is not finite or is negative.
    """
    discount = _validate_price(amount, "amount")

    def apply(price: float) -> float:
        value = _validate_price(price)
        return max(value - discount, 0.0)

    return apply


def min_price(floor: float) -> Rule:
    """Create a rule that keeps a price at or above a floor.

    Args:
        floor: Minimum allowed price.

    Returns:
        A rule that raises a lower price to the floor.

    Raises:
        TypeError: If ``floor`` is not a number.
        ValueError: If ``floor`` is not finite or is negative.
    """
    minimum = _validate_price(floor, "floor")

    def apply(price: float) -> float:
        value = _validate_price(price)
        return max(value, minimum)

    return apply


def apply_discounts(price: float, rules: Sequence[Rule]) -> float:
    """Apply discount rules to a price in order.

    Args:
        price: Starting price.
        rules: Sequence of rule functions to apply from left to right.

    Returns:
        The final price after every rule has been applied.

    Raises:
        TypeError: If the price is not a number, ``rules`` is not a sequence,
            a rule is not callable, or a rule returns a non-number.
        ValueError: If the price or a rule result is negative or not finite.
    """
    value = _validate_price(price)

    if not isinstance(rules, Sequence):
        raise TypeError("rules must be a sequence of callables.")

    for rule in rules:
        if not callable(rule):
            raise TypeError("Each rule must be callable.")
        result = rule(value)
        if isinstance(result, bool) or not isinstance(result, (int, float)):
            raise TypeError("A rule must return a number.")
        value = _validate_price(float(result), "rule result")

    return value


def main() -> None:
    """Run sample rule pipelines and print the final prices."""
    print(
        apply_discounts(
            2000.0,
            [percent_off(10), flat_off(100), min_price(500)],
        )
    )
    print(
        apply_discounts(
            550.0,
            [percent_off(10), flat_off(100), min_price(500)],
        )
    )


if __name__ == "__main__":
    main()
