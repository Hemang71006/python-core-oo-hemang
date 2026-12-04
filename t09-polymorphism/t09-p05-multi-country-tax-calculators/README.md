# T09-P05: Multi-Country Tax Calculators

## Difficulty

Hard

## Industry Scenario

A global SaaS company charges tax per region: GST in India, VAT in the UAE and
state sales tax in California. A new country is added every few months, so the
tax code must grow by adding policies, not by editing a growing `if/elif`
chain.

## Problem Statement

Create a `TaxPolicy` interface, a `@register("IN")` decorator and policies for
India, the UAE and California. Write `tax_for(region, amount)` that looks up
the region and returns the tax as a new `Money` object. Reuse the `Money` value
object from Topic 7, Problem 5.

## Requirements

- `TaxPolicy` defines the common tax-calculation interface.
- `register(region)` is a decorator that adds a policy class to a registry.
- `tax_for()` delegates to the registered policy instead of branching on
  region names.
- India uses 18% GST, the UAE uses 5% VAT and California uses 7.25% sales tax.
- Unknown regions raise `UnknownRegionError`.
- All calculations use `Decimal` and round to two decimal places.
- The returned `Money` keeps the currency of the input amount.
- A currency that does not belong to the region is rejected.
- Adding a region requires only a new registered policy class.

## Concepts Learned

- Polymorphism through a registry of implementations
- Decorators that register classes at import time
- Delegating instead of branching with `if/elif`
- Abstract base classes as a policy interface
- Reusing an existing value object without modifying its module
- Monetary arithmetic with `Decimal`

## Implementation Explanation

### Reusing the Topic 7 `Money` class

Topic 7 stores `Money` inside a problem folder whose name contains hyphens and
whose file is called `main.py`. That name is not an importable package, and
importing `main` would clash with this problem's own module, so a normal
`import` is not clean. Changing Topic 7 is not allowed.

Instead, this problem loads the original file by path with `importlib`, keeping
the real Topic 7 class rather than copying it:

```python
spec = importlib.util.spec_from_file_location("t07_p05_money", module_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
Money = getattr(module, "Money")
```

The loaded module is executed under a different name, so its `main()` guard
does not run. Because the class is loaded at runtime, `MoneyLike` is a small
`Protocol` describing the `amount` and `currency` properties for the type
checker.

### The registry

`_POLICIES` maps a region code to a policy class. `register()` returns a
decorator that fills that map:

```python
@register("IN")
class IndiaGstPolicy(PercentageTaxPolicy):
    currency = "INR"
    rate = Decimal("0.18")
```

Importing the module runs the decorators, so the registry is complete before
any call to `tax_for()`. `tax_for()` only normalizes the region, looks up the
class and calls `tax()`:

```python
policy = policy_class()
return policy.tax(amount)
```

This is polymorphism with a registry: the caller sees one function, while each
region supplies its own behavior. A new region needs a new policy class and its
`@register` line; `tax_for()` is never edited.

`PercentageTaxPolicy` performs the shared calculation, multiplies by the
policy's rate, rounds to `0.01` with `ROUND_HALF_UP` and creates a new `Money`
in the input currency. The region's expected currency is checked before the
calculation so a mismatch cannot silently produce a wrong result.

## Sample Input

```python
from decimal import Decimal

tax_for("IN", Money(Decimal("1000"), "INR"))
tax_for("AE", Money(Decimal("1000"), "AED"))
tax_for("US-CA", Money(Decimal("1000"), "USD"))
```

## Sample Output

```text
Money(180.00, 'INR')
Money(50.00, 'AED')
Money(72.50, 'USD')
```

Calculations:

- India: `1000 × 18% = 180.00` INR.
- UAE: `1000 × 5% = 50.00` AED.
- California: `1000 × 7.25% = 72.50` USD.

## How to Run

From this problem folder:

```powershell
python main.py
```

Run it from inside the repository so the Topic 7 `Money` file is found at the
expected relative path.
