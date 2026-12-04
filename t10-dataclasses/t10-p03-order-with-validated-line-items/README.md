# T10-P03: Order with Validated Line Items

## Difficulty

Intermediate

## Industry Scenario

An e-commerce order service accepts line items for an order. Each line item
must carry a positive quantity and a non-negative unit price, otherwise the
order is invalid. The service also needs the order total, but the total must
always reflect the current line items rather than a stored number that can go
stale.

## Problem Statement

Create a `LineItem` dataclass with `sku`, `qty` and `unit_price`, and an
`Order` dataclass with `order_id` and `items`. Validate each line item in
`__post_init__()` and add a computed `total` property to `Order`.

## Requirements

- Use `__post_init__()` in `LineItem`.
- Validate that quantity is greater than zero.
- Validate that unit price is not negative.
- Raise clear `ValueError` messages.
- Add a computed `total` property to `Order`.
- Calculate total by summing `qty * unit_price` for all items.
- An empty order has a total of `0`.
- Do not store total separately; it must be calculated from items.

## Concepts Learned

- Running validation automatically with `__post_init__()`.
- Raising clear `ValueError` messages for invalid data.
- Exposing a computed value with a `@property`.
- Deriving values from existing data instead of duplicating state.

## Important Dataclass Features Used

- `__post_init__()` runs custom validation right after the generated
  `__init__` finishes.
- A `@property` computes `total` on demand from the current `items`.

## Sample Input

```python
order = Order(
    "O1",
    [
        LineItem("P1", 2, 499.0),
        LineItem("P2", 1, 150.0),
    ],
)

print(order.total)

Order("O2", [LineItem("P2", 0, 150.0)])
```

## Expected Output

```text
1148.0
ValueError: qty must be positive for sku P2
```

The runnable example also confirms that a negative unit price is rejected:

```text
ValueError: unit_price must be non-negative for sku P3
```

## Implementation Explanation

`LineItem.__post_init__()` checks `qty` and `unit_price` as soon as the object
is created and raises a `ValueError` with the offending `sku` when a value is
invalid. `Order.total` is a property that sums `qty * unit_price` over the
current `items`, so it is always consistent with the line items and returns
`0.0` for an empty order. The example prints the total for a valid order and
then shows the two validation failures being raised and caught.

## Important Edge Cases

- An empty order returns a total of `0`.
- `qty` of zero or a negative value is rejected.
- A negative `unit_price` is rejected; zero is allowed.

## How to Run

From this problem folder:

```powershell
python src/orders/order.py
```