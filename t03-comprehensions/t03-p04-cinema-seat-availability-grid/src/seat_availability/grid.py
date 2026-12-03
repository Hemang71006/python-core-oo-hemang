"""Analyse a cinema seat grid using nested comprehensions."""


def _validate_grid(grid: list[list[int]]) -> list[list[int]]:
    """Validate the seat grid and return an independent copy.

    Args:
        grid: Rows of seat values, where ``1`` is booked and ``0`` is free.

    Returns:
        A validated copy of the grid.

    Raises:
        TypeError: If the grid or a row has the wrong type.
        ValueError: If the grid has more than 26 rows, a row is empty, rows
            have different lengths, or a seat value is not ``0`` or ``1``.
    """
    if not isinstance(grid, list):
        raise TypeError("grid must be a list of rows.")
    if len(grid) > 26:
        raise ValueError("grid cannot have more than 26 rows.")

    validated: list[list[int]] = []
    width: int | None = None
    for row in grid:
        if not isinstance(row, list):
            raise TypeError("Each grid row must be a list.")
        if not row:
            raise ValueError("Grid rows cannot be empty.")
        if width is None:
            width = len(row)
        elif len(row) != width:
            raise ValueError("All grid rows must have the same length.")

        checked: list[int] = []
        for seat in row:
            if isinstance(seat, bool) or not isinstance(seat, int):
                raise TypeError("Seat values must be ints.")
            if seat not in (0, 1):
                raise ValueError("Seat values must be 0 or 1.")
            checked.append(seat)
        validated.append(checked)

    return validated


def analyze_seats(
    grid: list[list[int]],
) -> tuple[list[str], list[float], list[float]]:
    """Return free seat labels and row and column occupancy percentages.

    Args:
        grid: Rows of seat values, where ``1`` is booked and ``0`` is free.

    Returns:
        Free seat labels, row occupancy percentages and column occupancy
        percentages, each rounded to one decimal place.

    Raises:
        TypeError: If the grid or a row has the wrong type.
        ValueError: If the grid is not a valid rectangular seat map.
    """
    seats = _validate_grid(grid)
    if not seats:
        return [], [], []

    free_seats = [
        f"{chr(ord('A') + row_index)}{seat_index + 1}"
        for row_index, row in enumerate(seats)
        for seat_index, seat in enumerate(row)
        if seat == 0
    ]
    row_occupancy = [round(sum(row) / len(row) * 100, 1) for row in seats]
    column_occupancy = [
        round(sum(column) / len(seats) * 100, 1) for column in zip(*seats)
    ]

    return free_seats, row_occupancy, column_occupancy


def main() -> None:
    """Run the sample grid and display free seats and occupancy."""
    grid = [
        [1, 0, 1],
        [0, 0, 1],
        [1, 1, 0],
    ]

    free, row_occupancy, column_occupancy = analyze_seats(grid)
    print(f"free = {free}")
    print(f"row_occupancy = {row_occupancy}")
    print(f"column_occupancy = {column_occupancy}")


if __name__ == "__main__":
    main()
