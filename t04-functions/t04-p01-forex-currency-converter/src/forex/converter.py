"""Convert currency amounts with default and custom exchange rates."""

import math

DEFAULT_RATES: dict[str, dict[str, float]] = {
    "USD": {"INR": 83.0, "EUR": 0.92},
    "EUR": {"USD": 1.09, "INR": 90.0},
    "INR": {"USD": 0.012},
}


def _validate_amount(amount: float) -> float:
    """Validate and return the amount as a float.

    Args:
        amount: Amount to convert.

    Returns:
        The amount as a finite, non-negative float.

    Raises:
        TypeError: If the amount is not a number.
        ValueError: If the amount is not finite or is negative.
    """
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise TypeError("amount must be a number.")

    value = float(amount)
    if not math.isfinite(value):
        raise ValueError("amount must be finite.")
    if value < 0:
        raise ValueError("amount cannot be negative.")
    return value


def _validate_fee(fee_pct: float) -> float:
    """Validate and return the service fee percentage.

    Args:
        fee_pct: Fee percentage to deduct from the converted amount.

    Returns:
        The fee percentage as a float between ``0`` and ``100``.

    Raises:
        TypeError: If the fee is not a number.
        ValueError: If the fee is outside the range ``0`` to ``100``.
    """
    if isinstance(fee_pct, bool) or not isinstance(fee_pct, (int, float)):
        raise TypeError("fee_pct must be a number.")

    value = float(fee_pct)
    if not math.isfinite(value):
        raise ValueError("fee_pct must be finite.")
    if value < 0 or value > 100:
        raise ValueError("fee_pct must be between 0 and 100.")
    return value


def _normalize_currency(code: str, label: str) -> str:
    """Validate and normalize a currency code.

    Args:
        code: Currency code supplied by the caller.
        label: Parameter name used in error messages.

    Returns:
        The uppercase currency code.

    Raises:
        TypeError: If the code is not a string.
        ValueError: If the code is empty.
    """
    if not isinstance(code, str):
        raise TypeError(f"{label} must be a string.")
    normalized = code.strip().upper()
    if not normalized:
        raise ValueError(f"{label} cannot be empty.")
    return normalized


def _lookup_rate(
    from_cur: str,
    to_cur: str,
    rates: dict[str, dict[str, float]] | None,
) -> float:
    """Return the exchange rate for a currency pair.

    Args:
        from_cur: Source currency code.
        to_cur: Target currency code.
        rates: Optional custom nested rate table.

    Returns:
        The exchange rate for the requested pair.

    Raises:
        TypeError: If the rate table or a rate value has the wrong type.
        ValueError: If the pair is unsupported or the rate is not positive.
    """
    if from_cur == to_cur:
        return 1.0

    if rates is not None and not isinstance(rates, dict):
        raise TypeError("rates must be a dict or None.")

    table = DEFAULT_RATES if rates is None else rates
    targets = table.get(from_cur)
    if not isinstance(targets, dict):
        raise ValueError(f"Unsupported source currency: {from_cur}.")
    if to_cur not in targets:
        raise ValueError(f"Unsupported currency pair: {from_cur} -> {to_cur}.")

    rate = targets[to_cur]
    if isinstance(rate, bool) or not isinstance(rate, (int, float)):
        raise TypeError(f"Rate for {from_cur} -> {to_cur} must be a number.")

    value = float(rate)
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"Rate for {from_cur} -> {to_cur} must be positive.")
    return value


def convert(
    amount: float,
    from_cur: str = "USD",
    to_cur: str = "INR",
    rates: dict[str, dict[str, float]] | None = None,
    *,
    fee_pct: float = 0.0,
) -> float:
    """Convert an amount between currencies and apply an optional fee.

    Args:
        amount: Amount to convert.
        from_cur: Source currency code, ``"USD"`` by default.
        to_cur: Target currency code, ``"INR"`` by default.
        rates: Optional nested rate table keyed by source and target currency.
        fee_pct: Keyword-only service fee percentage deducted from the result.

    Returns:
        The final converted amount rounded to two decimal places.

    Raises:
        TypeError: If an argument has the wrong type.
        ValueError: If an argument is invalid or the pair is unsupported.
    """
    amount_value = _validate_amount(amount)
    source = _normalize_currency(from_cur, "from_cur")
    target = _normalize_currency(to_cur, "to_cur")
    fee = _validate_fee(fee_pct)

    converted = amount_value * _lookup_rate(source, target, rates)
    final_amount = converted * (1 - fee / 100)
    return round(final_amount, 2)


def main() -> None:
    """Run sample conversions and print the results."""
    print(f"{convert(100):.2f}")
    print(f"{convert(100, fee_pct=1.5):.2f}")


if __name__ == "__main__":
    main()
