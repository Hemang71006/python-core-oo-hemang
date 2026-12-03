# T03-P05: Memory-Efficient Revenue Aggregation

## Industry Scenario

A finance job processes one million orders and must compare a list-based
calculation with a lazy generator-based calculation to reduce memory use.

## Problem Statement

Implement a function in `src/revenue_aggregation/aggregation.py` that computes
the total revenue for orders above 1000 using both a list comprehension and a
generator expression, measures peak memory for each approach with
`tracemalloc`, and reports the results.

## Concepts Used

- List comprehensions for eager data creation
- Generator expressions for lazy evaluation
- `tracemalloc` for peak memory measurement
- Dataclasses for a clear result structure
- Input validation with `TypeError` and `ValueError`

## Function Signature

```python
def measure_revenue(n: int = 1_000_000) -> RevenueMeasurement:
```

`RevenueMeasurement` contains `list_total`, `generator_total`,
`list_peak_mb`, `generator_peak_mb` and a `memory_difference_mb` property.

## Sample Input

```python
n = 1_000_000
# Order amount for each index: amount = i % 2000
# Keep only amounts greater than 1000.
```

## Sample Output

```text
Total revenue (amount > 1000): 749250000
List comprehension total : 749250000
Generator expression total: 749250000
List comprehension peak memory : 18.000 MB
Generator expression peak memory: 0.001 MB
Memory difference: 17.999 MB
```

Memory values are indicative and depend on the machine and Python build. They
are never asserted as exact values.

## Approach

1. Generate order amounts on the fly from `i % 2000` and keep amounts above
   1000.
2. Sum the selected amounts using a list comprehension and measure peak memory
   with `tracemalloc`.
3. Stop tracing, then repeat the same calculation with a generator expression
   and measure its peak memory independently.
4. Confirm both totals are identical.
5. Return both totals, both memory measurements and their difference.

A generator expression uses less memory because it yields one amount at a time
instead of building and storing a complete list of selected amounts.

## Important Edge Cases

- `n = 0` produces a total of zero for both approaches.
- Negative or non-integer values of `n` are rejected.
- Memory figures vary by machine and must not be treated as exact.
- The expected total is calculated by the program, not hardcoded.
- Tracing is stopped between measurements so the two results are independent.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t03-comprehensions/t03-p05-memory-efficient-revenue-aggregation/src/revenue_aggregation/aggregation.py
```
