"""Apply a 10% salary revision to Engineering employees."""


def _validate_employees(
    employees: dict[str, dict[str, object]],
) -> list[tuple[str, str, int]]:
    """Validate employee records and return name-department-salary triples.

    Args:
        employees: Employee name mapped to a department and salary record.

    Returns:
        A list of validated ``(name, department, salary)`` triples.

    Raises:
        TypeError: If the input, a record or a salary has the wrong type.
        ValueError: If a name or department is empty or a salary is negative.
    """
    if not isinstance(employees, dict):
        raise TypeError("employees must be a dict.")

    validated: list[tuple[str, str, int]] = []
    for name, details in employees.items():
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Employee name must be a non-empty string.")
        if not isinstance(details, dict):
            raise TypeError(f"Details for {name!r} must be a dict.")

        department = details.get("dept")
        salary = details.get("salary")

        if not isinstance(department, str) or not department.strip():
            raise ValueError(f"Department for {name!r} must be a non-empty string.")
        if isinstance(salary, bool) or not isinstance(salary, int):
            raise TypeError(f"Salary for {name!r} must be an int.")
        if salary < 0:
            raise ValueError(f"Salary for {name!r} cannot be negative.")

        validated.append((name, department, salary))

    return validated


def revise_engineering_salaries(
    employees: dict[str, dict[str, object]],
) -> dict[str, int]:
    """Return Engineering employees with a 10% salary increase.

    Args:
        employees: Employee name mapped to a department and salary record.

    Returns:
        Engineering employee names mapped to rounded revised salaries.

    Raises:
        TypeError: If the input, a record or a salary has the wrong type.
        ValueError: If a name or department is empty or a salary is negative.
    """
    validated = _validate_employees(employees)
    return {
        name: round(salary * 1.10)
        for name, department, salary in validated
        if department == "Eng"
    }


def main() -> None:
    """Run the sample input and display the revised salaries."""
    employees: dict[str, dict[str, object]] = {
        "Asha": {"dept": "Eng", "salary": 80000},
        "Ravi": {"dept": "HR", "salary": 50000},
        "Meena": {"dept": "Eng", "salary": 90000},
    }

    print(revise_engineering_salaries(employees))


if __name__ == "__main__":
    main()
