# T08-P02: Payroll for Engineers and Managers

## Difficulty

Intermediate

## Industry Scenario

A payroll system shares employee data across roles but pays each role
differently. Engineers receive a performance bonus, while managers receive a
fixed allowance for every direct report. Both roles must keep the common
employee data and base calculation in one place.

## Problem Statement

Create an `Employee(name, base_salary)` base class with `monthly_pay()`.
Create `Engineer(name, base_salary, bonus_pct)` and
`Manager(name, base_salary, team_size)` subclasses. Use
`super().__init__()` and extend the parent calculation instead of copying it.

## Requirements

- Engineer pay is the base salary plus a bonus based on `bonus_pct`.
- Manager pay is the base salary plus Rs. 2,000 per direct report.
- Subclasses must call `super().__init__()`.
- `monthly_pay()` must reuse the parent result and extend it.
- Validate the salary, the bonus percentage and the team size.
- Use clear method names and type hints.

## Concepts Learned

- Extending a base class with `super().__init__()`
- Extending a parent method with `super().monthly_pay()`
- Multilevel specialization of shared behavior
- Adding subclass-only state and validation
- Avoiding duplicated logic across subclasses

## Implementation Explanation

`Employee` validates and stores the name and base salary. Its `monthly_pay()`
returns the base salary, which is the common part of every role's pay.

`Engineer` passes the shared fields to `super().__init__()` and then validates
its own `bonus_pct`. Its `monthly_pay()` asks the parent for the base pay and
adds `base_salary * bonus_pct / 100`.

`Manager` does the same for its `team_size` and adds
`2000 * team_size` on top of the parent result.

Neither subclass repeats the parent's salary storage or base calculation, so a
change to the shared logic automatically applies to both roles.

## Sample Input

```python
print(Engineer("Asha", 80000, bonus_pct=10).monthly_pay())
print(Manager("Ravi", 100000, team_size=5).monthly_pay())
```

## Sample Output

```text
88000.0
110000
```

Engineer: `80000 + (80000 * 10 / 100)` = `80000 + 8000.0` = `88000.0`.

Manager: `100000 + (2000 * 5)` = `100000 + 10000` = `110000`.

## How to Run

From this problem folder:

```powershell
python main.py
```
