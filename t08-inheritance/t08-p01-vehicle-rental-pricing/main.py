"""
Problem: Vehicle Rental Pricing
Author: Hemang
Date: 04-12-2026
"""

import math


class Vehicle:
    """Represent a rental vehicle with a daily rate."""

    def __init__(self, name: str, daily_rate: int | float) -> None:
        if not isinstance(name, str):
            raise TypeError("name must be a string.")
        if not name.strip():
            raise ValueError("name cannot be empty.")
        if isinstance(daily_rate, bool) or not isinstance(daily_rate, (int, float)):
            raise TypeError("daily_rate must be a number.")
        if not math.isfinite(daily_rate) or daily_rate <= 0:
            raise ValueError("daily_rate must be finite and positive.")

        self._name = name.strip()
        self._daily_rate = daily_rate

    @property
    def name(self) -> str:
        """Return the vehicle name."""
        return self._name

    @property
    def daily_rate(self) -> int | float:
        """Return the base daily rental rate."""
        return self._daily_rate

    def rent_cost(self, days: int | float) -> int | float:
        """Return the rental cost for the given number of days."""
        if isinstance(days, bool) or not isinstance(days, (int, float)):
            raise TypeError("days must be a number.")
        if not math.isfinite(days) or days <= 0:
            raise ValueError("days must be finite and positive.")

        return self._daily_rate * days


class Car(Vehicle):
    """Represent a car with mandatory daily insurance."""

    DAILY_RATE: int = 2000
    INSURANCE_PER_DAY: int = 300

    def __init__(self, name: str) -> None:
        super().__init__(name, self.DAILY_RATE)

    def rent_cost(self, days: int | float) -> int | float:
        # Reuse the base daily-rate calculation, then add mandatory insurance.
        return super().rent_cost(days) + self.INSURANCE_PER_DAY * days


class Bike(Vehicle):
    """Represent a bike that has no insurance charges."""

    DAILY_RATE: int = 500

    def __init__(self, name: str) -> None:
        super().__init__(name, self.DAILY_RATE)


def main() -> None:
    """Run the vehicle rental pricing example."""
    print(Car("Swift").rent_cost(3))
    print(Bike("Splendor").rent_cost(3))


if __name__ == "__main__":
    main()
