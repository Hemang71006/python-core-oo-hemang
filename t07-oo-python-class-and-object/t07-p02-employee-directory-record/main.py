"""
Problem: Employee Directory Record
Author: Hemang
Date: 2026-12-04
"""


class Employee:
    """Store an employee record with readable and debug representations."""

    def __init__(self, emp_id: int, name: str, dept: str, salary: int) -> None:
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.salary = salary

    def __str__(self) -> str:
        """Return a concise description for people reading the directory."""
        # Keep the display format distinct from the developer representation.
        return f"{self.name} ({self.emp_id}) - {self.dept}"

    def __repr__(self) -> str:
        """Return an explicit representation useful while debugging."""
        return (
            f"Employee(emp_id={self.emp_id!r}, name={self.name!r}, "
            f"dept={self.dept!r}, salary={self.salary!r})"
        )


def main() -> None:
    """Run the employee directory example."""
    employee = Employee(101, "Asha", "Engineering", 80000)
    print(employee)
    print(repr(employee))


if __name__ == "__main__":
    main()
