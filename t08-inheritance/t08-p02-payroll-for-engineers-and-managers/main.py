"""
Problem: Payroll for Engineers and Managers
Author: Hemang
Date: 04-12-2026
"""

import math


class Employee:
    """Represent an employee who earns a base monthly salary."""

    def __init__(self, name: str, base_salary: int | float) -> None:
        if not isinstance(name, str):
            raise TypeError("name must be a string.")
        if not name.strip():
            raise ValueError("name cannot be empty.")
        if isinstance(base_salary, bool) or not isinstance(base_salary, (int, float)):
            raise TypeError("base_salary must be a number.")
        if not math.isfinite(base_salary) or base_salary < 0:
            raise ValueError("base_salary must be finite and non-negative.")

        self._name = name.strip()
        self._base_salary = base_salary

    @property
    def name(self) -> str:
        """Return the employee name."""
        return self._name

    @property
    def base_salary(self) -> int | float:
        """Return the monthly base salary."""
        return self._base_salary

    def monthly_pay(self) -> int | float:
        """Return the monthly pay before any subclass addition."""
        return self._base_salary


class Engineer(Employee):
    """Represent an engineer who earns a performance bonus."""

    def __init__(
        self,
        name: str,
        base_salary: int | float,
        bonus_pct: int | float,
    ) -> None:
        super().__init__(name, base_salary)
        if isinstance(bonus_pct, bool) or not isinstance(bonus_pct, (int, float)):
            raise TypeError("bonus_pct must be a number.")
        if not math.isfinite(bonus_pct) or bonus_pct < 0:
            raise ValueError("bonus_pct must be finite and non-negative.")

        self._bonus_pct = bonus_pct

    def monthly_pay(self) -> int | float:
        # Extend the base pay with a bonus calculated from that base pay.
        bonus = self.base_salary * self._bonus_pct / 100
        return super().monthly_pay() + bonus


class Manager(Employee):
    """Represent a manager who earns an allowance per direct report."""

    TEAM_ALLOWANCE: int = 2000

    def __init__(
        self,
        name: str,
        base_salary: int | float,
        team_size: int,
    ) -> None:
        super().__init__(name, base_salary)
        if isinstance(team_size, bool) or not isinstance(team_size, int):
            raise TypeError("team_size must be an integer.")
        if team_size < 0:
            raise ValueError("team_size must be non-negative.")

        self._team_size = team_size

    def monthly_pay(self) -> int | float:
        # Extend the base pay with an allowance for every direct report.
        return super().monthly_pay() + self.TEAM_ALLOWANCE * self._team_size


def main() -> None:
    """Run the payroll example."""
    print(Engineer("Asha", 80000, bonus_pct=10).monthly_pay())
    print(Manager("Ravi", 100000, team_size=5).monthly_pay())


if __name__ == "__main__":
    main()
