# T09-P01: Flooring Cost Estimator for Mixed Room Shapes

## Difficulty

Easy

## Industry Scenario

An interior-design firm tiles rooms of different shapes: rectangular rooms,
round alcoves and triangular corner nooks. The estimator must price every room
the same way even though each shape calculates its area differently.

## Problem Statement

Create a `Shape` base class with an `area()` method and the subclasses
`Rectangle`, `Circle` and `Triangle`. Write `estimate_cost(shapes,
rate_per_sqm)` so it can total any collection of shapes without checking which
concrete class each object belongs to.

## Requirements

- `Rectangle` area is length × width.
- `Circle` area is π × radius², using `math.pi`.
- `Triangle` area is 0.5 × base × height.
- `Shape.area()` defines the common interface and raises
  `NotImplementedError` if a subclass does not override it.
- `estimate_cost()` returns the individual areas, the total area and the cost
  for the requested rate.
- The function must never use `isinstance()` or the concrete shape type.
- The cost must be calculated from the real areas, not from rounded displays.
- Dimensions must be positive and the rate must be non-negative.

## Concepts Learned

- A common interface with method overriding
- Polymorphism through a shared base class
- Programming to an interface instead of a concrete type
- Using `math.pi` for accurate geometry
- Separating internal precision from displayed precision

## Implementation Explanation

`Shape` declares `area()` as the single interface that every room shape
provides. Each subclass stores its own dimensions and overrides `area()` with
the correct geometry formula. `Rectangle` returns `length * width`, `Circle`
returns `math.pi * radius ** 2` and `Triangle` returns
`0.5 * base * height`.

`estimate_cost()` only knows that it receives shapes. Its loop asks each object
for `area()` and Python dispatches the call to the correct subclass at runtime:

```python
areas = [shape.area() for shape in shapes]
```

That single line is the polymorphism: one call site, one method name, many
behaviors. Adding a hexagon later means creating a `Hexagon(Shape)` class and
changing nothing in `estimate_cost()`.

The returned areas stay unrounded so the total and the cost are accurate. Only
the printed values are rounded to two decimals.

## Sample Input

```python
shapes = [
    Rectangle(5, 4),
    Circle(2),
    Triangle(base=6, height=3),
]

estimate_cost(shapes, rate_per_sqm=50)
```

## Sample Output

```text
areas = [20.0, 12.57, 9.0]
total_area = 41.57
cost = 2078.32
```

The real total area is `20 + 12.566... + 9 = 41.566...`, so the cost is
`41.566... × 50 = 2078.31...`, which prints as `2078.32`.

## How to Run

From this problem folder:

```powershell
python main.py
```
