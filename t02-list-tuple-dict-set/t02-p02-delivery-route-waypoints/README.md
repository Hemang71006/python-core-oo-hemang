# T02-P02: Delivery Route Waypoints

## Topic

Topic 2: List, Tuple, Dictionary and Set

## Industry Scenario

A food-delivery application stores each route stop as a latitude and longitude
pair. These coordinates should not be accidentally modified after a route has
been planned, because changing a stop would silently change the delivery path.

## Problem Statement

Implement a reusable function in `src/route_waypoints/waypoints.py`:

```python
def analyze_waypoints(
    coordinates: list[tuple[float, float]],
) -> tuple[
    tuple[float, float],
    tuple[float, float],
    tuple[float, float, float, float],
]:
```

The function identifies the first coordinate as the start point, the last
coordinate as the end point, and calculates the bounding box that contains the
whole route.

## Input Description

Each coordinate is ordered as `(latitude, longitude)`.

- `coordinates` is a list of at least two coordinate tuples.
- Latitude and longitude values may be integers or floats; they are normalized
  to floats in the returned result.
- Booleans are not accepted as coordinates.
- `NaN` and infinite values are rejected.
- The input list and its tuples are never modified.

Invalid container types or point shapes raise `TypeError`. An empty list, a
single coordinate, or a non-finite value raises `ValueError`.

## Concepts Learned

- Tuples for fixed, immutable coordinate pairs
- Tuple unpacking
- Lists containing tuples
- `min()` and `max()` for bounding boxes
- `TypeError` for invalid structure or value types
- `ValueError` for invalid route size or non-finite values
- Input validation before processing
- Preserving caller data by returning new tuples

## Sample Input

```python
coordinates = [
    (13.08, 80.27),
    (13.00, 80.20),
    (12.97, 80.22),
]
```

## Expected Output

```text
start = (13.08, 80.27)
end = (12.97, 80.22)
bounding_box = (12.97, 13.08, 80.2, 80.27)
```

## Tuple Immutability Demonstration

The module includes a separate `demonstrate_immutability()` function. It
attempts the following assignment:

```python
point = (13.08, 80.27)
point[0] = 14.00
```

Python raises a `TypeError` because tuples do not support item assignment. The
demonstration catches that error and returns a message, so the program does not
crash.

## Approach

1. Validate that the input is a list with at least two coordinates.
2. Check that every point is a two-item tuple.
3. Validate each latitude and longitude as a finite numeric value.
4. Build a normalized copy of the coordinates as floats.
5. Unpack the first and last points as the start and end points.
6. Use list comprehensions with tuple unpacking to collect latitudes and
   longitudes separately.
7. Use `min()` and `max()` to build the bounding box in the required order:
   minimum latitude, maximum latitude, minimum longitude, maximum longitude.

## Edge Cases Handled

- Normal three-coordinate route
- Two-coordinate route
- Empty route or single-coordinate route
- Negative latitude or longitude
- Identical coordinates
- Minimum and maximum values at different positions
- Integer coordinates normalized to floats
- Boolean coordinates rejected
- `NaN` and infinite coordinates rejected
- Invalid container type or point shape
- Invalid numeric value types
- Original list and tuples left unchanged
- Tuple item assignment caught as a `TypeError` without crashing

## Complexity

For `n` coordinates, validation and bounding-box calculation are `O(n)`. The
normalized copy and the latitude/longitude lists use `O(n)` extra space.

## Execution

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t02-list-tuple-dict-set/t02-p02-delivery-route-waypoints/src/route_waypoints/waypoints.py
```
