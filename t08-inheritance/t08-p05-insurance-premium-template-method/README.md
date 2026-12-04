# T08-P05: Insurance Premium Engine with Template Method

## Difficulty

Hard

## Industry Scenario

An insurer sells health and motor policies. Both follow the same premium
workflow: find the base premium, add a risk loading and subtract discounts.
Only the individual steps differ per product, so the workflow should live in
one place and each product should implement its own steps.

## Problem Statement

Create an abstract `Policy` class whose concrete `premium()` method runs a
fixed workflow - `base_premium()`, `risk_loading()` and `discounts()` - and
implement `HealthPolicy` and `MotorPolicy` for the varying steps.

## Requirements

- `Policy` must be an abstract base class built with `abc`.
- `premium()` must define the fixed workflow and must not be duplicated in
  subclasses.
- Subclasses implement `base_premium()`, `risk_loading()` and `discounts()`.
- Health policy: base is 1% of the sum insured, age 40 and above loads 20% of
  the base, and smokers load 30% of the base.
- Motor policy: base is 3% of the IDV, there is no risk loading, and the
  no-claim bonus reduces the base by `ncb_pct` percent.
- Validate age, sum insured, IDV and percentage values.
- Use clear type hints.

## Concepts Learned

- Abstract base classes with `abc.ABC` and `@abstractmethod`
- The Template Method pattern
- Keeping a fixed algorithm in the parent and varying only the steps
- Programming to an abstract interface
- Input validation in a constructor

## Implementation Explanation

`Policy` is an abstract base class. Its `premium()` method is concrete and
defines the fixed template:

```text
premium = base_premium() + risk_loading() - discounts()
```

Only the three steps are abstract, so every product must provide them but no
product can accidentally change the workflow order. If a subclass forgets a
step, it cannot be instantiated.

### Template Method pattern

The Template Method pattern keeps the overall algorithm in one place and lets
subclasses customize individual steps:

- `HealthPolicy` computes `base_premium()` as 1% of the sum insured, adds 20%
  of the base when the age is 40 or above, adds 30% of the base for smokers and
  applies no discount.
- `MotorPolicy` computes `base_premium()` as 3% of the IDV, adds no risk
  loading and returns the no-claim bonus as its discount.

Because `premium()` always calls the same three steps in the same order, adding
a third product only means implementing those three methods.

## Sample Input

```python
print(HealthPolicy(age=45, sum_insured=500000, smoker=True).premium())
print(MotorPolicy(idv=600000, ncb_pct=20).premium())
```

## Sample Output

```text
7500.0
14400.0
```

Health:

- Base = 1% of 500,000 = 5,000
- Age loading = 20% of 5,000 = 1,000
- Smoker loading = 30% of 5,000 = 1,500
- Total = 5,000 + 1,000 + 1,500 = 7,500

Motor:

- Base = 3% of 600,000 = 18,000
- Risk loading = 0
- No-claim discount = 20% of 18,000 = 3,600
- Total = 18,000 + 0 - 3,600 = 14,400

## How to Run

From this problem folder:

```powershell
python main.py
```
