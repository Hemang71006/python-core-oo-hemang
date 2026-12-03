"""
Problem: Resilient Exchange-Rate Client

Demonstrates decorator factories, closures, retries, TTL caching, and
dependency injection for an unreliable exchange-rate function.
"""

import functools
import math
import time
from collections.abc import Callable
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def _validate_non_negative(value: float, name: str) -> float:
    """Validate and return a finite non-negative number.

    Args:
        value: Numeric value supplied by the caller.
        name: Parameter name used in error messages.

    Returns:
        The value as a non-negative float.

    Raises:
        TypeError: If the value is not a number.
        ValueError: If the value is not finite or is negative.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number.")

    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite.")
    if number < 0:
        raise ValueError(f"{name} cannot be negative.")
    return number


def retry(
    times: int = 3,
    *,
    delay: float = 0.0,
    sleep: Callable[[float], None] = time.sleep,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Create a decorator that retries a failing function.

    ``times`` is the total number of attempts, including the first call.

    Args:
        times: Total attempts, at least ``1``.
        delay: Seconds to wait between attempts.
        sleep: Injectable sleep function used between attempts.

    Returns:
        A decorator that retries the wrapped function.

    Raises:
        TypeError: If an argument has the wrong type.
        ValueError: If ``times`` is below ``1`` or ``delay`` is invalid.
    """
    if isinstance(times, bool) or not isinstance(times, int):
        raise TypeError("times must be an int.")
    if times < 1:
        raise ValueError("times must be at least 1.")

    delay_value = _validate_non_negative(delay, "delay")
    if not callable(sleep):
        raise TypeError("sleep must be callable.")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        if not callable(func):
            raise TypeError("retry can only decorate callables.")

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise
                    sleep(delay_value)
            raise RuntimeError("retry loop did not run.")

        return wrapper

    return decorator


def ttl_cache(
    seconds: float = 60.0,
    *,
    clock: Callable[[], float] = time.monotonic,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Create a decorator that caches successful results for a limited time.

    Args:
        seconds: Time-to-live for each cached result.
        clock: Injectable clock used to read the current time.

    Returns:
        A decorator that caches successful results.

    Raises:
        TypeError: If an argument has the wrong type.
        ValueError: If ``seconds`` is not finite or is negative.
    """
    ttl = _validate_non_negative(seconds, "seconds")
    if not callable(clock):
        raise TypeError("clock must be callable.")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        if not callable(func):
            raise TypeError("ttl_cache can only decorate callables.")

        cache: dict[object, tuple[float, R]] = {}

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            key: object = (args, tuple(sorted(kwargs.items())))
            try:
                hash(key)
            except TypeError:
                return func(*args, **kwargs)

            now = float(clock())
            entry = cache.get(key)
            if entry is not None:
                expires_at, cached_result = entry
                if now < expires_at:
                    return cached_result
                del cache[key]

            result = func(*args, **kwargs)
            cache[key] = (now + ttl, result)
            return result

        return wrapper

    return decorator


def main() -> None:
    """Demonstrate retry and cache behavior without real waiting."""
    current_time = 0.0
    attempts = 0

    def fake_clock() -> float:
        return current_time

    def fake_sleep(seconds: float) -> None:
        nonlocal current_time
        current_time += seconds

    @ttl_cache(seconds=60, clock=fake_clock)
    @retry(times=3, sleep=fake_sleep)
    def get_rate(currency: str) -> float:
        """Return the exchange rate for a currency."""
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            print(f"attempt {attempts} failed")
            raise ConnectionError("temporary failure")
        return 83.2

    print(get_rate("USD"))
    current_time += 10
    print(f"cache hit {get_rate('USD')}")
    print(f"underlying calls = {attempts}")
    current_time += 60
    print(f"after cache expiry {get_rate('USD')}")
    print(f"underlying calls after expiry = {attempts}")


if __name__ == "__main__":
    main()
