# T10-P01: Retail Product Catalog Records

## Difficulty

Easy

## Industry Scenario

A retail back-office system loads a product catalog where each record has a
`sku`, a `name` and a `price`. Catalog records must stay immutable so that a
price cannot be changed by accident once it is loaded, and the team needs a
quick way to list products from cheapest to most expensive.

## Problem Statement

Create a `Product` dataclass with `sku`, `name` and `price` fields using
`@dataclass(frozen=True)`. Build a list of products, sort them by price with
`sorted()` and a simple lambda, and demonstrate that changing a field on a
frozen object raises `FrozenInstanceError`.

## Requirements

- Use `@dataclass(frozen=True)` for `Product`.
- Create a list of `Product` objects.
- Sort the products by price using `sorted()` and a simple lambda.
- Show that modifying a frozen object's field raises `FrozenInstanceError`.
- Do not add custom sorting methods or comparison logic.

## Concepts Learned

- Declaring a record with the `@dataclass` decorator.
- Making a dataclass immutable with `frozen=True`.
- Sorting objects with `sorted()` and a `key` lambda.
- Handling `FrozenInstanceError` safely with `try`/`except`.

## Important Dataclass Features Used

- `@dataclass(frozen=True)` generates an immutable class whose fields cannot be
  reassigned after construction.

## Sample Input

```python
items = [
    Product("P3", "Mouse", 499),
    Product("P1", "Keyboard", 1299),
    Product("P2", "Cable", 99),
]

print([product.name for product in sorted(items, key=lambda p: p.price)])

items[0].price = 1
```

## Expected Output

```text
['Cable', 'Mouse', 'Keyboard']
FrozenInstanceError: cannot assign to field 'price'
```

## Implementation Explanation

`Product` is a frozen dataclass, so every instance is immutable. The example
builds three products and prints their names ordered by price using
`sorted(items, key=lambda p: p.price)`. The frozen guard is demonstrated with a
`try`/`except` that catches `FrozenInstanceError` and prints its message, so the
program still shows the sorted result first and never crashes.

## Important Edge Cases

- Sorting is ascending by price; equal prices keep their original order.
- Any attempt to assign to a field of a frozen instance raises
  `FrozenInstanceError`, which the example catches instead of terminating.

## How to Run

From this problem folder:

```powershell
python src/retail_catalog/product.py
```