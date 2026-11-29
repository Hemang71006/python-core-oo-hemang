"""Normalize inconsistent vendor price feeds into Decimal values."""

from decimal import Decimal, InvalidOperation

# A single constant keeps the required two-decimal money format in one place.
TWO_DECIMAL_PLACES = Decimal("0.01")


def normalize_price(value: int | float | str | None) -> Decimal | None:
    """Convert one vendor price into a two-decimal ``Decimal``.

    Args:
        value: A price supplied as an ``int``, ``float``, string or ``None``.

    Returns:
        A ``Decimal`` quantized to exactly two decimal places, or ``None``
        when the vendor sent no price.

    Raises:
        TypeError: If the value has an unsupported type (including ``bool``).
        ValueError: If a string is empty/malformed or a number is not finite.
    """
    if value is None:
        return None

    # bool is a subclass of int, so an explicit check is needed to stop
    # True/False from being silently treated as prices of 1.00/0.00.
    if isinstance(value, bool):
        raise TypeError("Boolean values are not valid prices.")

    if isinstance(value, str):
        # Vendors mix thousands separators with stray spaces, so remove all
        # whitespace and commas before asking Decimal to parse the string.
        cleaned_value = "".join(value.split()).replace(",", "")

        if not cleaned_value:
            raise ValueError("Price string cannot be empty.")

        try:
            price = Decimal(cleaned_value)
        except InvalidOperation as error:
            raise ValueError(f"Invalid price string: {value!r}") from error
    elif isinstance(value, (int, float)):
        # Decimal(str(value)) preserves the visible decimal value and avoids
        # carrying binary floating-point artifacts into the monetary result.
        price = Decimal(str(value))
    else:
        # This branch is reached when a caller ignores the type hint and
        # supplies, for example, a list instead of a scalar price.
        raise TypeError(f"Unsupported price type: {type(value).__name__}")

    if not price.is_finite():
        raise ValueError("Price must be a finite number.")

    # Default ROUND_HALF_EVEN rounding is applied while adding the exact
    # two-decimal exponent expected at checkout.
    return price.quantize(TWO_DECIMAL_PLACES)


def main() -> None:
    """Normalize the workbook sample feed and display the results."""
    sample_feed: list[int | float | str | None] = [
        499,
        499.5,
        "1,299.00",
        " 79 ",
        None,
    ]

    print([normalize_price(value) for value in sample_feed])


if __name__ == "__main__":
    main()
