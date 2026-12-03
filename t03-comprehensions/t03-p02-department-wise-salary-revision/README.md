# T03-P02: Department-wise Salary Revision

## Industry Scenario

The HR team has approved a 10% salary raise for employees in the Engineering
department.

## Problem Statement

Implement a function in `src/salary_revision/revision.py` that returns a new
dictionary containing only Engineering employees, with each salary increased by
10% and rounded to whole rupees.

## Concepts Used

- Dictionary comprehensions for filtering and transforming records
- Nested dictionaries for employee details
- `round()` for whole-rupee salaries
- Input validation with `TypeError` and `ValueError`

## Function Signature

```python
def revise_engineering_salaries(
    employees: dict[str, dict[str, object]],
) -> dict[str, int]:
```

## Sample Input

```python
employees = {
    "Asha": {"dept": "Eng", "salary": 80000},
    "Ravi": {"dept": "HR", "salary": 50000},
    "Meena": {"dept": "Eng", "salary": 90000},
}
```

## Sample Output

```text
{'Asha': 88000, 'Meena': 99000}
```

## Approach

1. Validate every employee record, department and salary.
2. Use a dictionary comprehension to keep employees whose department is `"Eng"`.
3. Multiply each kept salary by `1.10` and round it to a whole rupee value.
4. Return the new dictionary without changing the input.

## Important Edge Cases

- An empty dictionary returns an empty dictionary.
- Employees from other departments are excluded.
- A salary of zero stays zero.
- Negative salaries are rejected.
- Missing, empty or non-string departments are rejected.
- The input dictionary and nested records are not modified.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t03-comprehensions/t03-p02-department-wise-salary-revision/src/salary_revision/revision.py
```
