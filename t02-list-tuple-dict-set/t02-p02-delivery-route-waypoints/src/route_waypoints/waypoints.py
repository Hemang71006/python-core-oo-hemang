"""Analyze delivery route waypoints stored as immutable coordinate tuples."""

from math import isfinite


def _validate_coordinates(
    coordinates: list[tuple[float, float]],
) -> list[tuple[float, float]]:
    """Validate route coordinates and return a normalized copy.

    Each point must be a two-item ``(latitude, longitude)`` tuple. Numeric
    values may be ``int`` or ``float``, but booleans, ``NaN`` and infinities
    are rejected. Returning a copy keeps the caller's list and tuples untouched.

    Args:
        coordinates: Ordered delivery stops as latitude/longitude pairs.

    Returns:
        A new list of validated coordinate tuples with float values.

    Raises:
        TypeError: If the container, point shape or value type is invalid.
        ValueError: If fewer than two points are supplied or a value is not
            finite.
    """
    if not isinstance(coordinates, list):
        raise TypeError("Coordinates must be supplied as a list.")

    if len(coordinates) < 2:
        raise ValueError("At least two coordinates are required.")

    validated: list[tuple[float, float]] = []
    for position, point in enumerate(coordinates, start=1):
        if not isinstance(point, tuple) or len(point) != 2:
            raise TypeError(
                f"Coordinate {position} must be a (latitude, longitude) tuple."
            )

        latitude, longitude = point
        for label, value in (
            ("latitude", latitude),
            ("longitude", longitude),
        ):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError(
                    f"Coordinate {position} {label} must be an int or float."
                )
            if not isfinite(float(value)):
                raise ValueError(
                    f"Coordinate {position} {label} must be a finite number."
                )

        validated.append((float(latitude), float(longitude)))

    return validated


def analyze_waypoints(
    coordinates: list[tuple[float, float]],
) -> tuple[
    tuple[float, float],
    tuple[float, float],
    tuple[float, float, float, float],
]:
    """Return the start, end and bounding box of a delivery route.

    Coordinates are ordered as ``(latitude, longitude)``. The bounding box is
    ``(min_latitude, max_latitude, min_longitude, max_longitude)``.

    Args:
        coordinates: At least two ordered latitude/longitude tuples.

    Returns:
        The start point, end point and bounding box.

    Raises:
        TypeError: If the coordinate structure or value types are invalid.
        ValueError: If fewer than two points are supplied or a value is not
            finite.
    """
    points = _validate_coordinates(coordinates)

    start_latitude, start_longitude = points[0]
    end_latitude, end_longitude = points[-1]

    latitudes = [latitude for latitude, _ in points]
    longitudes = [longitude for _, longitude in points]

    bounding_box = (
        min(latitudes),
        max(latitudes),
        min(longitudes),
        max(longitudes),
    )

    return (
        (start_latitude, start_longitude),
        (end_latitude, end_longitude),
        bounding_box,
    )


def demonstrate_immutability() -> str:
    """Attempt tuple item assignment and catch the resulting TypeError."""
    point = (13.08, 80.27)
    try:
        point[0] = 14.00  # type: ignore[index]
    except TypeError as error:
        return f"Tuple assignment failed as expected: {error}"
    return "Unexpected: tuple assignment succeeded."


def main() -> None:
    """Run the workbook sample and display the exact expected result."""
    coordinates = [
        (13.08, 80.27),
        (13.00, 80.20),
        (12.97, 80.22),
    ]

    start, end, bounding_box = analyze_waypoints(coordinates)
    print(f"start = {start}")
    print(f"end = {end}")
    print(f"bounding_box = {bounding_box}")


if __name__ == "__main__":
    main()
