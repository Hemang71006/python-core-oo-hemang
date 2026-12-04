# T07-P05: Money Value Object for a Billing System

## Difficulty

Hard

## Industry Scenario

A billing system needs money values that retain exact decimal precision,
cannot be changed after creation, and cannot be accidentally combined across
currencies.

## Problem Statement

Create an immutable `Money(amount: Decimal, currency: str)` value object.
Support addition, subtraction, integer multiplication, equality, ordering,
hashing and an informative representation.

## Requirements

- Use `Decimal` only for monetary arithmetic and reject non-finite amounts.
- Require a three-letter uppercase currency code.
- Raise `CurrencyMismatchError` when adding, subtracting or ordering different
  currencies.
- Support multiplication by integers only; reject booleans and other types.
- Keep the object immutable and make equality consistent with hashing.
- Allow same-currency amounts to be sorted.
- Preserve decimal digits, including trailing zeros, in `repr()`.

## Concepts Learned

- Decimal arithmetic for monetary values
- Immutable value objects
- Operator overloading with special methods
- Equality and hashing for sets and dictionary keys
- Rejecting ambiguous cross-currency operations

## Implementation Explanation

`Money` accepts finite `Decimal` amounts and uppercase three-letter currency
codes. Its slotted attributes are set during construction and subsequent
attribute assignment is rejected. Arithmetic returns new `Money` objects.
Equality compares both amount and currency, hashing uses the same fields, and
ordering raises `CurrencyMismatchError` unless both values share a currency.

## Sample Input

```python
a = Money(Decimal("100.00"), "INR")
b = Money(Decimal("50.50"), "INR")

print(a + b)
print(a * 3)
print(sorted([a, b]))

try:
    print(Money(Decimal("1"), "USD") + a)
except CurrencyMismatchError as error:
    print(f"{type(error).__name__}: {error}")
```

## Sample Output

```text
Money(150.50, 'INR')
Money(300.00, 'INR')
[Money(50.50, 'INR'), Money(100.00, 'INR')]
CurrencyMismatchError: cannot add USD to INR
```

## How to Run

From this problem folder:

```powershell
python main.py
```
