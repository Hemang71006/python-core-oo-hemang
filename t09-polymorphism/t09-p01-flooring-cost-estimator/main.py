"""
Problem: Flooring Cost Estimator for Mixed Room Shapes
Author: Hemang
Date: 04-12-2026
"""

import math
from typing import Iterable


def _positive_number(value: float, name: str) -> float:
    """Validate a strictly positive number and return it as a float."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number.")
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be finite and positive.")
    return float(value)


def _non_negative_number(value: float, name: str) -> float:
    """Validate a non-negative number and return it as a float."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number.")
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{name} must be finite and non-negative.")
    return float(value)


class Shape:
    """Represent any room shape that can report its own area."""

    def area(self) -> float:
        """Return the area in square metres."""
        raise NotImplementedError("subclasses must implement area()")


class Rectangle(Shape):
    """Represent a rectangular room."""

    def __init__(self, length: float, width: float) -> None:
        self._length = _positive_number(length, "length")
        self._width = _positive_number(width, "width")

    def area(self) -> float:
        """Return length times width."""
        return self._length * self._width


class Circle(Shape):
    """Represent a round alcove."""

    def __init__(self, radius: float) -> None:
        self._radius = _positive_number(radius, "radius")

    def area(self) -> float:
        """Return pi times the squared radius."""
        return math.pi * self._radius**2


class Triangle(Shape):
    """Represent a triangular corner nook."""

    def __init__(self, base: float, height: float) -> None:
        self._base = _positive_number(base, "base")
        self._height = _positive_number(height, "height")

    def area(self) -> float:
        """Return half of the base times the height."""
        return 0.5 * self._base * self._height


def estimate_cost(
    shapes: Iterable[Shape], rate_per_sqm: float
) -> tuple[list[float], float, float]:
    """Return the areas, the total area and the cost for any shape collection."""
    rate = _non_negative_number(rate_per_sqm, "rate_per_sqm")

    # Polymorphism: call area() on every shape without checking its concrete type.
    areas = [shape.area() for shape in shapes]
    total_area = sum(areas)
    cost = total_area * rate

    return areas, total_area, cost


def main() -> None:
    """Run the flooring cost estimator example."""
    shapes = [
        Rectangle(5, 4),
        Circle(2),
        Triangle(base=6, height=3),
    ]

    areas, total_area, cost = estimate_cost(shapes, rate_per_sqm=50)

    print(f"areas = {[round(area, 2) for area in areas]}")
    print(f"total_area = {total_area:.2f}")
    print(f"cost = {cost:.2f}")


if __name__ == "__main__":
    main()
