# T07-P02: Employee Directory Record

## Difficulty

Easy

## Industry Scenario

A human-resources directory stores employee details and needs both a
human-readable listing and a more explicit representation for debugging.

## Problem Statement

Create `Employee(emp_id, name, dept, salary)`. Implement `__str__()` for a
concise directory entry and `__repr__()` for an unambiguous developer view.

## Requirements

- Store the employee ID, name, department and salary.
- Format `str(employee)` as `Name (ID) - Department`.
- Include every field in `repr(employee)` using clear field names.

## Concepts Learned

- Initializing object attributes
- The difference between `__str__()` and `__repr__()`
- Using `!r` to make debug output unambiguous

## Implementation Explanation

The constructor stores the four employee fields. `__str__()` formats the
directory entry for people, while `__repr__()` names each field and uses its
representation so strings are quoted in debug output.

## Sample Input

```python
employee = Employee(101, "Asha", "Engineering", 80000)
print(employee)
print(repr(employee))
```

## Sample Output

```text
Asha (101) - Engineering
Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)
```

## How to Run

From this problem folder:

```powershell
python main.py
```
