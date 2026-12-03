# T03-P01: In-Stock Product Listing

## Industry Scenario

An e-commerce storefront needs to highlight products that customers can buy
right now.

## Problem Statement

Implement a function in `src/product_listing/listing.py` that returns the names
of products with stock greater than zero, with each name converted to uppercase.

## Concepts Used

- List comprehensions for filtering and transforming records
- Dictionaries for product records
- Input validation with `TypeError` and `ValueError`

## Function Signature

```python
def list_in_stock(products: list[dict[str, object]]) -> list[str]:
```

## Sample Input

```python
products = [
    {"name": "Laptop", "stock": 5},
    {"name": "Mouse", "stock": 12},
    {"name": "Webcam", "stock": 0},
]
```

## Sample Output

```text
['LAPTOP', 'MOUSE']
```

## Approach

1. Validate each product record, its name and its stock value.
2. Use a list comprehension to keep products with stock greater than zero.
3. Convert each kept product name to uppercase in the same comprehension.
4. Return the new list without changing the input records.

## Important Edge Cases

- An empty product list returns an empty list.
- Products with zero stock are skipped.
- Negative stock values are rejected.
- Missing, empty or non-string names are rejected.
- The input list and records are not modified.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t03-comprehensions/t03-p01-in-stock-product-listing/src/product_listing/listing.py
```
