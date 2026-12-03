# T04-P01: Forex Currency Converter

## Industry Scenario

A travel-payments service converts customer amounts between currencies and
needs a small, reliable conversion function with sensible default rates.

## Problem Statement

Implement a function in `src/forex/converter.py` that converts an amount from
one currency to another. The function uses a default exchange-rate table,
supports custom rates, and can deduct an optional service fee.

## Concepts Used

- Default parameter values
- Keyword-only arguments
- Nested dictionaries for exchange rates
- Input validation with `TypeError` and `ValueError`
- Rounding to two decimal places

## Function Signature

```python
def convert(
    amount: float,
    from_cur: str = "USD",
    to_cur: str = "INR",
    rates: dict[str, dict[str, float]] | None = None,
    *,
    fee_pct: float = 0.0,
) -> float:
```

## Sample Input

```python
convert(100)
convert(100, fee_pct=1.5)
```

## Sample Output

```text
8300.0
8175.5
```

Output values are rounded to two decimal places, so the program prints them as
`8300.00` and `8175.50`. The second result deducts a 1.5% service fee from the
converted amount.

## Approach

1. Validate the amount, currency codes and fee percentage.
2. Use the default USD to INR rate of `83.0` when no custom rates are given.
3. Look up the rate for the requested currency pair in a nested rate table.
4. Multiply the amount by the rate.
5. Deduct the service fee and round the final amount to two decimal places.

The caller's rate mapping is only read, never modified.

## Important Edge Cases

- Converting a currency to itself returns the same amount.
- A fee of `0.0` leaves the converted amount unchanged.
- A `fee_pct` of `100` returns zero.
- Negative or non-finite amounts are rejected.
- Non-numeric amounts, rates or fees are rejected with `TypeError`.
- Negative fees or fees above `100` are rejected with `ValueError`.
- Unsupported currency pairs raise `ValueError`.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t04-functions/t04-p01-forex-currency-converter/src/forex/converter.py
```
