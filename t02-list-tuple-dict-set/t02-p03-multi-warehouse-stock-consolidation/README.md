# T02-P03: Multi-Warehouse Stock Consolidation

## Industry Scenario

A retailer keeps stock counts for each SKU in two warehouses. The inventory
team needs one combined count per SKU and a list of items that must be
reordered.

## Problem Statement

Implement a function in `src/stock_consolidation/inventory.py` that merges two
warehouse stock dictionaries by adding quantities for the same SKU. It then
returns the SKUs whose total is at or below a reorder level, sorted by SKU.

## Concepts Used

- Dictionaries for SKU-to-quantity stock records
- `dict.get()` for safe default values while merging
- `sorted()` for a stable low-stock list
- Input validation with `TypeError` and `ValueError`

## Function Signature

```python
def consolidate_stock(
    warehouse_a: dict[str, int],
    warehouse_b: dict[str, int],
    reorder_level: int,
) -> tuple[dict[str, int], list[str]]:
```

## Sample Input

```python
warehouse_a = {"SKU1": 10, "SKU2": 0, "SKU3": 5}
warehouse_b = {"SKU1": 4, "SKU3": 2, "SKU4": 9}
reorder_level = 7
```

## Sample Output

```text
merged = {'SKU1': 14, 'SKU2': 0, 'SKU3': 7, 'SKU4': 9}
low_stock = ['SKU2', 'SKU3']
```

## Approach

1. Validate both dictionaries and their non-negative integer quantities.
2. Copy the first warehouse and add the second warehouse's quantities using
   `dict.get()`.
3. Collect every SKU whose merged quantity is at or below `reorder_level`.
4. Sort the low-stock SKUs and return them with the merged dictionary.

## Important Edge Cases

- Empty dictionaries return an empty merged dictionary and an empty list.
- SKUs that appear in only one warehouse keep their quantity.
- A quantity of zero is valid and can appear in the low-stock list.
- Negative quantities, booleans and non-integer values are rejected.
- The input dictionaries are not modified.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t02-list-tuple-dict-set/t02-p03-multi-warehouse-stock-consolidation/src/stock_consolidation/inventory.py
```
