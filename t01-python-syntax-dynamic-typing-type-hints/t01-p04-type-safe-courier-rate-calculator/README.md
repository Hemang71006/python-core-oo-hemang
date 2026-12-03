# T01-P04: Type-Safe Courier Rate Calculator

## Topic

Topic 1: Python Syntax, Dynamic Typing and Type Hints

## Industry Scenario

A courier company calculates shipping costs from a service type, parcel weight,
delivery zone and optional insurance. Invalid service names and zones should be
caught before they reach the calculator, and money calculations must stay
exact.

## Problem Statement

Implement a reusable function in `src/courier_rate/calculator.py`:

```python
def ship_cost(
    service: Literal["standard", "express"],
    weight_kg: float,
    zone: Literal["local", "national"],
    insured: bool = False,
) -> Decimal:
```

The function returns the final shipping cost as a `Decimal` with exactly two
decimal places.

## Concepts Learned

- `Literal` type hints for a closed set of valid values
- `Decimal` for accurate monetary calculations
- Decimal constants for rates, multipliers and percentages
- Formatting money with `quantize()`
- Static type checking and runtime validation
- Reusable functions with clear type hints

## Function Signature

```python
def ship_cost(
    service: Literal["standard", "express"],
    weight_kg: float,
    zone: Literal["local", "national"],
    insured: bool = False,
) -> Decimal:
```

## Service and Zone Options

| Service | Accepted value |
|---|---|
| Standard | `"standard"` |
| Express | `"express"` |

| Zone | Accepted value |
|---|---|
| Local | `"local"` |
| National | `"national"` |

`Literal` annotations restrict the service and zone to these exact values, so
a type checker can report an invalid value such as `"overnight"` before the
program runs.

## Shipping Rate Rules

| Service | Base charge | Per kg |
|---|---:|---:|
| Standard | Rs. 40 | Rs. 12 |
| Express | Rs. 90 | Rs. 20 |

- Local shipping applies no multiplier.
- National shipping multiplies the service cost by `1.5`.
- Insurance adds `2%` after the zone multiplier.
- The final result is rounded to two decimal places with `Decimal`.

## Sample Input

```python
ship_cost("express", 2.5, "national", insured=True)
```

## Expected Output

```text
214.20
```

## Simple Calculation

```text
Express base charge = 90
Weight charge       = 2.5 * 20 = 50
Subtotal            = 90 + 50 = 140
National zone       = 140 * 1.5 = 210
Insurance           = 210 * 0.02 = 4.20
Final cost          = 214.20
```

## Validation Behavior

- `Literal` restricts valid service and zone values at type-check time.
- If a caller bypasses the hints and passes an unknown service or zone, the
  function raises `ValueError`.
- Negative, `NaN` and infinite weights raise `ValueError`.
- Zero weight is accepted.
- `Decimal` keeps the money calculation exact and avoids binary float
  artifacts.

## Edge Cases

- Standard and express services
- Local and national zones
- Insured and uninsured shipments
- Zero weight
- Negative weight
- `NaN` or infinite weight
- Unknown service or zone passed at runtime

## Execution

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t01-p04-type-safe-courier-rate-calculator/src/courier_rate/calculator.py
```
