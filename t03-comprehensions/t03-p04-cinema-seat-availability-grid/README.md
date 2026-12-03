# T03-P04: Cinema Seat Availability Grid

## Industry Scenario

A ticketing platform stores each cinema screen as a grid of seats, where booked
and free seats are marked with `1` and `0`.

## Problem Statement

Implement a function in `src/seat_availability/grid.py` that returns the labels
of free seats together with row and column occupancy percentages.

## Concepts Used

- Nested list comprehensions for flattening a 2D grid
- `enumerate()` for row and seat indexes
- `zip(*grid)` for column-wise processing
- `round()` for one-decimal percentages
- Input validation with `TypeError` and `ValueError`

## Function Signature

```python
def analyze_seats(
    grid: list[list[int]],
) -> tuple[list[str], list[float], list[float]]:
```

## Sample Input

```python
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0],
]
```

## Sample Output

```text
free = ['A2', 'B1', 'B2', 'C3']
row_occupancy = [66.7, 33.3, 66.7]
column_occupancy = [66.7, 33.3, 66.7]
```

## Approach

1. Validate that the grid is rectangular, that each row is non-empty and that
   every seat value is `0` or `1`.
2. Use a nested list comprehension to flatten free seats into labels such as
   `A2`, using row letters and one-based seat numbers.
3. Calculate row occupancy from the booked seats in each row.
4. Calculate column occupancy from `zip(*grid)`.
5. Round every occupancy value to one decimal place.

## Important Edge Cases

- An empty grid returns empty free seats and empty occupancy lists.
- A fully booked grid has no free seats and 100.0% occupancy.
- A fully free grid lists every seat and shows 0.0% occupancy.
- Jagged rows, empty rows and values other than `0` or `1` are rejected.
- More than 26 rows are rejected because row labels use `A` to `Z`.
- The input grid is not modified.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t03-comprehensions/t03-p04-cinema-seat-availability-grid/src/seat_availability/grid.py
```
