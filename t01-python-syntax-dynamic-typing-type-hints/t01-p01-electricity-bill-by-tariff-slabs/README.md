
# T01-P01: Electricity Bill by Tariff Slabs

## Topic

Topic 1: Python Syntax, Dynamic Typing and Type Hints

## Difficulty

Easy

## Problem Statement

Calculate an electricity bill based on the units consumed using
progressive tariff slabs.

## Tariff Structure

| Units | Rate |
|---|---:|
| First 100 units | Free |
| 101–200 units | Rs. 2.50 per unit |
| Above 200 units | Rs. 4.00 per unit |
| Fixed monthly charge | Rs. 50 |

Negative electricity consumption must be rejected.

## Approach

1. Read the number of units consumed.
2. Validate that the units are non-negative.
3. Calculate the energy charge based on progressive tariff slabs.
4. Add the fixed monthly charge.
5. Display the bill details.

## Sample Input

```text
Units consumed: 250
```

## Sample Output

```text
Units: 250
Energy charge: 450.00
Fixed charge: 50.00
Total payable: 500.00
```

## Technologies and Concepts

- Python 3.13
- Variables and constants
- Conditional statements
- Functions
- Type hints
- TypedDict
- Exception handling

## Execution

From the repository root:

```powershell
.\.venv\Scripts\python.exe t01-p01-electricity-bill-by-tariff-slabs/src/electricity_bill/bill.py
```

## Validation

- Zero units
- Exactly 100 units
- Exactly 200 units
- More than 200 units
- Negative units
- Invalid input
