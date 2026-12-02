"""Compare list-comprehension and generator-expression memory use."""

import tracemalloc
from collections.abc import Callable
from dataclasses import dataclass

DEFAULT_ORDER_COUNT = 1_000_000


@dataclass(frozen=True)
class RevenueMeasurement:
    """Totals and peak memory measurements for both aggregation approaches."""

    list_total: int
    generator_total: int
    list_peak_mb: float
    generator_peak_mb: float

    @property
    def memory_difference_mb(self) -> float:
        """Return how much more memory the list approach used, in MB."""
        return self.list_peak_mb - self.generator_peak_mb


def _list_total(n: int) -> int:
    """Return the filtered revenue total using a list comprehension."""
    return sum([i % 2000 for i in range(n) if i % 2000 > 1000])


def _generator_total(n: int) -> int:
    """Return the filtered revenue total using a generator expression."""
    return sum(i % 2000 for i in range(n) if i % 2000 > 1000)


def _measure(func: Callable[[int], int], n: int) -> tuple[int, float]:
    """Measure one aggregation approach with tracemalloc.

    Args:
        func: Aggregation function that accepts an order count.
        n: Number of orders to process.

    Returns:
        The computed total and the peak traced memory in megabytes.
    """
    tracemalloc.start()
    try:
        total = func(n)
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    return total, peak / (1024 * 1024)


def measure_revenue(n: int = DEFAULT_ORDER_COUNT) -> RevenueMeasurement:
    """Compare totals and peak memory for both aggregation approaches.

    Args:
        n: Number of orders to process.

    Returns:
        Totals and peak memory measurements for the list and generator
        approaches.

    Raises:
        TypeError: If ``n`` is not an int.
        ValueError: If ``n`` is negative.
        RuntimeError: If the two approaches produce different totals.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an int.")
    if n < 0:
        raise ValueError("n cannot be negative.")

    list_total, list_peak_mb = _measure(_list_total, n)
    generator_total, generator_peak_mb = _measure(_generator_total, n)

    if list_total != generator_total:
        raise RuntimeError("list and generator totals do not match.")

    return RevenueMeasurement(
        list_total=list_total,
        generator_total=generator_total,
        list_peak_mb=list_peak_mb,
        generator_peak_mb=generator_peak_mb,
    )


def main() -> None:
    """Run the comparison and display totals and memory measurements."""
    measurement = measure_revenue()

    print(f"Total revenue (amount > 1000): {measurement.list_total}")
    print(f"List comprehension total : {measurement.list_total}")
    print(f"Generator expression total: {measurement.generator_total}")
    print(f"List comprehension peak memory : {measurement.list_peak_mb:.3f} MB")
    print(f"Generator expression peak memory: {measurement.generator_peak_mb:.3f} MB")
    print(f"Memory difference: {measurement.memory_difference_mb:.3f} MB")


if __name__ == "__main__":
    main()
