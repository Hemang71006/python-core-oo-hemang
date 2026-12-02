"""Calculate BMI and classify the result into a health category."""

import math

UNDERWEIGHT_LIMIT = 18.5
NORMAL_LIMIT = 25.0
OVERWEIGHT_LIMIT = 30.0


def _validate_measurement(value: float, name: str) -> float:
    """Validate and return a positive body measurement.

    Args:
        value: Weight in kilograms or height in meters.
        name: Parameter name used in error messages.

    Returns:
        The measurement as a positive float.

    Raises:
        TypeError: If the measurement is not a number.
        ValueError: If the measurement is not finite or not positive.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number.")

    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite.")
    if number <= 0:
        raise ValueError(f"{name} must be positive.")
    return number


def _category(bmi: float) -> str:
    """Return the health category for a BMI value.

    Args:
        bmi: Body mass index rounded to two decimal places.

    Returns:
        The matching health category.
    """
    if bmi < UNDERWEIGHT_LIMIT:
        return "Underweight"
    if bmi < NORMAL_LIMIT:
        return "Normal"
    if bmi < OVERWEIGHT_LIMIT:
        return "Overweight"
    return "Obese"


def bmi_and_category(weight_kg: float, height_m: float) -> tuple[float, str]:
    """Calculate BMI and return it with its health category.

    Args:
        weight_kg: Weight in kilograms.
        height_m: Height in meters.

    Returns:
        A tuple of the BMI rounded to two decimal places and its category.

    Raises:
        TypeError: If weight or height is not a number.
        ValueError: If weight or height is not finite or not positive.
    """
    weight = _validate_measurement(weight_kg, "weight_kg")
    height = _validate_measurement(height_m, "height_m")

    bmi = round(weight / (height**2), 2)
    return bmi, _category(bmi)


def main() -> None:
    """Run sample screenings and print the results."""
    print(bmi_and_category(70, 1.75))
    print(bmi_and_category(95, 1.70))


if __name__ == "__main__":
    main()
