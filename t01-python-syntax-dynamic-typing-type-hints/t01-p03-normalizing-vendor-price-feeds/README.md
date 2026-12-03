# T01-P03: Normalizing Vendor Price Feeds

## Topic

Topic 1: Python Syntax, Dynamic Typing and Type Hints

## Industry Scenario

A marketplace receives prices from several vendors. One vendor sends integers,
another sends floats, some send strings containing commas or extra spaces, and
some send no price at all. Checkout needs one predictable money format.

## Problem Statement

Implement a reusable function in `src/vendor_price_feed/normalizer.py`:

```python
def normalize_price(value: int | float | str | None) -> Decimal | None:
```

The function converts every supported price into a `Decimal` with exactly two
decimal places. `None` stays `None`, because a missing price is not the same as
a price of zero.

## Concepts Learned

- Union type hints: `int | float | str | None`
- Dynamic typing and an explicit accepted-type boundary
- `Decimal` for accurate monetary values
- Formatting money with `quantize()`
- The difference between `TypeError` and `ValueError`
- Why `bool` must be rejected even though it is a subclass of `int`

## Function Signature

```python
def normalize_price(value: int | float | str | None) -> Decimal | None:
```

## Supported Input Types

- `int`: converted to a two-decimal `Decimal`
- `float`: converted to a two-decimal `Decimal`
- `str`: spaces and commas are removed before parsing, so `"1,299.00"` and
  `" 79 "` are accepted
- `None`: returned as `None`
- Any other type, including `bool`: rejected with `TypeError`

## Sample Input

```python
[499, 499.5, "1,299.00", " 79 ", None]
```

## Expected Output

```text
[Decimal('499.00'), Decimal('499.50'), Decimal('1299.00'), Decimal('79.00'), None]
```

## How the Normalization Works

1. A missing value stays missing, so `None` returns `None`.
2. A string is cleaned by removing spaces and commas, then parsed as a
   `Decimal`.
3. A number is converted through its string form, preserving the visible value
   instead of carrying binary float artifacts into money arithmetic.
4. The result is formatted with exactly two decimal places.

## Validation Behavior

- `TypeError` means the value is the wrong kind of data, such as a list or a
  boolean.
- `ValueError` means the value is a string or number but cannot be used, such
  as an empty string, a malformed string, `NaN`, or infinity.
- Invalid input is reported clearly instead of being silently converted into a
  wrong price.

## Edge Cases

- `None` stays `None`
- Integer and float prices are formatted to two decimal places
- Strings with commas or surrounding spaces are accepted
- Empty or malformed strings are rejected
- `True` and `False` are rejected
- Unsupported types such as a list are rejected
- `NaN` and infinite values are rejected

## Execution

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t01-p03-normalizing-vendor-price-feeds/src/vendor_price_feed/normalizer.py
```
