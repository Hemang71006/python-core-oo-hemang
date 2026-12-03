# T05-P03: E-Commerce Toolkit Package Layout

## Industry Scenario

An online shop needs reusable pricing and inventory helpers that can be
organized into clear Python packages.

## Problem Statement

Build an `ecom` package with pricing and inventory subpackages. Expose a
top-level function that totals product prices after an optional discount and
GST.

## Concepts Learned

- Python packages and subpackages
- Relative imports between package modules
- A small, explicit public API
- Validation of prices, rates, and stock quantities

## Package Structure

```text
ecom/
├── __init__.py
├── pricing/
│   ├── __init__.py
│   ├── tax.py
│   └── discount.py
└── inventory/
    ├── __init__.py
    └── stock.py
```

## Important Functions

- `ecom.calculate_total(prices, gst_rate=0.18, discount_rate=0.0)` calculates
  the discounted subtotal plus GST.
- `ecom.pricing.tax.gst(amount, rate=0.18)` returns the tax amount.
- `ecom.pricing.discount.apply_discount(amount, discount_rate)` applies a
  fractional discount rate such as `0.10` for 10%.
- `ecom.inventory.stock.is_in_stock(available, requested)` checks availability.
- `ecom.inventory.stock.reserve_stock(available, requested)` returns remaining
  stock or raises `ValueError` if stock is insufficient.

## Sample Input

```python
from ecom import calculate_total
from ecom.pricing.tax import gst

print(calculate_total([1000], gst_rate=0.18))
print(gst(1000))
```

## Expected Output

```text
1180.0
180.0
```

## Approach

The top-level package imports tax and discount helpers using relative imports.
`calculate_total` sums the prices, applies the discount, calculates GST on the
discounted subtotal, and rounds the final total to two decimal places. Inventory
helpers are kept in their own subpackage.

## Important Edge Cases

- Prices and amounts must be finite and non-negative.
- GST and discount rates must be between `0.0` and `1.0`.
- An empty price iterable totals `0.0`.
- Stock quantities must be non-negative integers.
- Reserving more stock than is available raises `ValueError`.

## How to Run

From this problem folder in PowerShell:

```powershell
$env:PYTHONPATH = "src"
& ..\..\.venv\Scripts\python.exe -c "from ecom import calculate_total; print(calculate_total([1000], gst_rate=0.18))"
& ..\..\.venv\Scripts\python.exe -c "from ecom.pricing.tax import gst; print(gst(1000))"
```
