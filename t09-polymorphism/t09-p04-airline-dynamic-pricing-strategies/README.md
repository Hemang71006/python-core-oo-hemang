# T09-P04: Airline Dynamic Pricing Strategies

## Difficulty

Hard

## Industry Scenario

An airline adjusts fares with several rules at the same time: a last-minute
surcharge, an early-bird discount, a loyalty discount and, in some months, a
festival markup. The business team adds or retires rules regularly, so pricing
must be assembled from independent rules instead of one large calculation.

## Problem Statement

Create a `PricingStrategy` interface and the strategies `LastMinute`,
`EarlyBird` and `Loyalty`. Write `price(base, context, strategies)` that applies
the supplied strategies in order.

## Requirements

- `LastMinute` adds 40% when departure is within 7 days.
- `EarlyBird` subtracts 15% when departure is more than 60 days away.
- `Loyalty` subtracts 5% for Gold-tier customers.
- A strategy that does not apply must return the amount unchanged.
- `price()` applies strategies in exactly the order supplied.
- Each strategy decides on its own whether it applies.
- `price()` must not hardcode any individual rule.
- The base price and context values must be validated.
- Adding a strategy must not require changing `price()`.

## Concepts Learned

- The Strategy pattern: swapping algorithms behind one interface
- Selecting behavior at runtime with a context object
- Composing rules in a deliberate order
- Keeping pricing rules open for extension and closed for modification
- Validating shared context before delegating to strategies

## Implementation Explanation

`PricingStrategy` is an abstract base class with one method:

```python
def apply(self, amount, context) -> float
```

Each strategy inspects the context and returns either an adjusted amount or the
same amount when the rule does not apply. `LastMinute` checks
`days_to_departure <= 7`, `EarlyBird` checks `days_to_departure > 60` and
`Loyalty` checks the tier.

`price()` is deliberately unaware of those conditions. It validates the inputs
once and folds the strategies over the running price:

```python
current = float(base)
for strategy in strategies:
    current = strategy.apply(current, context)
```

Because the loop preserves the caller's order, the same set of strategies can
produce different totals. With the sample order, `EarlyBird` is skipped at
three days, `LastMinute` multiplies by 1.40 and `Loyalty` multiplies the result
by 0.95.

A new rule, such as a festival markup, is a new class with `apply()`; `price()`
does not change.

## Sample Input

```python
price(
    5000,
    context={"days_to_departure": 3, "tier": "Gold"},
    strategies=[EarlyBird(), LastMinute(), Loyalty()],
)
```

## Sample Output

```text
6650.0
```

Calculation:

- `EarlyBird` is skipped because departure is only 3 days away.
- `LastMinute`: `5000 × 1.40 = 7000`.
- `Loyalty`: `7000 × 0.95 = 6650`.

## How to Run

From this problem folder:

```powershell
python main.py
```
