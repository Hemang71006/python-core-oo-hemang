# T04-P04: Composable Discount Rules Engine

## Industry Scenario

An e-commerce checkout applies several discounts to a cart price. Campaigns
change often, so each discount is a small reusable rule that can be combined in
any order.

## Problem Statement

Implement rule factories in `src/discount_rules/engine.py` that return discount
functions, plus an `apply_discounts()` function that applies any sequence of
rules to a price.

## Concepts Used

- First-class functions
- Closures
- Functions that return functions
- Rule pipelines with `apply_discounts()`
- Input validation with `TypeError` and `ValueError`

## Function Signatures

```python
rule = Callable[[float], float]

def percent_off(pct: float) -> rule:
    ...

def flat_off(amount: float) -> rule:
    ...

def min_price(floor: float) -> rule:
    ...

def apply_discounts(price: float, rules: Sequence[rule]) -> float:
    ...
```

## Sample Input

```python
apply_discounts(
    2000.0,
    [percent_off(10), flat_off(100), min_price(500)],
)

apply_discounts(
    550.0,
    [percent_off(10), flat_off(100), min_price(500)],
)
```

## Sample Output

```text
1700.0
500.0
```

## Approach

1. Validate every factory argument when the factory is called.
2. Return a closure that applies the specific discount to a price.
3. `percent_off` keeps the remaining percentage of the price.
4. `flat_off` subtracts a fixed amount and never goes below zero.
5. `min_price` raises the price to the floor when it is lower.
6. `apply_discounts` validates the price and each rule, then applies the rules
   in the order supplied.

## Important Edge Cases

- An empty rules list returns the original price.
- A price exactly equal to the minimum floor is unchanged.
- Discounts that would go below the floor are raised back to the floor.
- A `percent_off(100)` rule returns zero.
- `flat_off` never returns a negative price.
- Negative prices, percentages above `100`, and negative discount amounts are
  rejected.
- Non-callable rules raise `TypeError`.
- Rules are independent and can be reused across calls.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t04-functions/t04-p04-composable-discount-rules-engine/src/discount_rules/engine.py
```
