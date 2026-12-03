"""Convert metric distances and weights for logistics calculations."""

import argparse
import math

KM_TO_MILES_FACTOR = 0.621371
KG_TO_POUNDS_FACTOR = 2.20462


def _validate_amount(amount: float, name: str) -> float:
    """Return a finite, non-negative amount as a float."""
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise TypeError(f"{name} must be a number.")

    value = float(amount)
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite.")
    if value < 0:
        raise ValueError(f"{name} cannot be negative.")
    return value


def km_to_miles(kilometers: float) -> float:
    """Convert kilometers to miles, rounded to two decimal places."""
    amount = _validate_amount(kilometers, "kilometers")
    return round(amount * KM_TO_MILES_FACTOR, 2)


def kg_to_lb(kilograms: float) -> float:
    """Convert kilograms to pounds, rounded to two decimal places."""
    amount = _validate_amount(kilograms, "kilograms")
    return round(amount * KG_TO_POUNDS_FACTOR, 2)


def _parse_amount(value: str) -> float:
    """Parse and validate a non-negative command-line amount."""
    try:
        amount = float(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("amount must be a number.") from error

    if not math.isfinite(amount) or amount < 0:
        raise argparse.ArgumentTypeError(
            "amount must be a finite, non-negative number."
        )
    return amount


def main() -> None:
    """Parse a metric amount and print its imperial conversion."""
    parser = argparse.ArgumentParser(
        description="Convert kilometers to miles or kilograms to pounds."
    )
    parser.add_argument("amount", type=_parse_amount)
    parser.add_argument("unit", choices=("km", "kg"))
    arguments = parser.parse_args()

    if arguments.unit == "km":
        print(f"{km_to_miles(arguments.amount):.2f} miles")
    else:
        print(f"{kg_to_lb(arguments.amount):.2f} pounds")


if __name__ == "__main__":
    main()
