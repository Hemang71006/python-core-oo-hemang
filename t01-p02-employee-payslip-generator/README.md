# T01-P02: Employee Payslip Generator

## Topic

Topic 1: Python Syntax, Dynamic Typing and Type Hints

## Difficulty

Easy

## Problem Statement

Generate an employee payslip using basic salary, HRA percentage,
and PF percentage.

## Input

- Employee name
- Basic salary
- HRA percentage
- PF percentage

## Salary Calculation

| Component | Formula |
|---|---|
| HRA | Basic Salary * HRA Percentage / 100 |
| Gross Salary | Basic Salary + HRA |
| PF | Basic Salary * PF Percentage / 100 |
| Net Pay | Gross Salary - PF |

## Approach

1. Read employee details.
2. Validate the input values.
3. Calculate HRA.
4. Calculate gross salary.
5. Calculate PF deduction.
6. Calculate net salary.
7. Display the payslip.

## Sample Input

```text
Employee name: Hemang
Basic salary: 30000
HRA percentage: 20
PF percentage: 12
```

## Sample Output

```text
========== EMPLOYEE PAYSLIP ==========
Employee       : Hemang
Basic Salary   : 30000.00
HRA            : 6000.00
Gross Salary   : 36000.00
PF Deduction   : 3600.00
--------------------------------------
Net Pay        : 32400.00
======================================
```

## Technologies and Concepts

- Python 3.13
- Variables and constants
- Functions
- Type hints
- TypedDict
- Arithmetic operations
- Exception handling

## Execution

From the repository root:

```powershell
.\.venv\Scripts\python.exe t01-p02-employee-payslip-generator/src/employee_payslip/payslip.py
```

## Validation

- Normal salary
- Zero salary
- Negative salary
- Negative HRA percentage
- Negative PF percentage
- Empty employee name
- Invalid numeric input
