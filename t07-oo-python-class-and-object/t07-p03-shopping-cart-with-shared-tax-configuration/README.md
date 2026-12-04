# T07-P03: Shopping Cart with Shared Tax Configuration

## Difficulty

Intermediate

## Industry Scenario

An online shop calculates each customer's cart independently while applying
the same tax rate across all carts.

## Problem Statement

Create a `Cart` class that stores items, calculates subtotal, tax and total,
and can be constructed from an iterable of item records.

## Requirements

- Define class attribute `TAX_RATE = 0.18`.
- Give every cart its own `items` list.
- Implement `add_item(name, price, qty)` and the `from_items()` factory.
- Implement `format_money()` as a static method.
- Expose `subtotal`, `tax` and `total` as read-only computed properties.
- Reject empty names, negative or non-finite prices, and non-positive or
  non-integer quantities.

## Concepts Learned

- Class attributes versus instance attributes
- Class methods as factory constructors
- Static methods for utility behavior
- Read-only computed properties
- Input validation and independent object state

## Implementation Explanation

`TAX_RATE` is shared configuration, while each constructor creates a fresh
`items` list. The factory adds records through `add_item()` so the same
validation is applied. The properties calculate totals from current items
instead of storing duplicated values.

## Sample Input

```python
cart = Cart.from_items([("Pen", 10, 5), ("Notebook", 50, 2)])
print(cart.subtotal, cart.tax, cart.total)
print(Cart.format_money(cart.total))
```

## Sample Output

```text
150 27.0 177.0
177.00
```

## How to Run

From this problem folder:

```powershell
python main.py
```
