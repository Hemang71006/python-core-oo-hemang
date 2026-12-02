# T04-P02: Patient BMI Screening

## Industry Scenario

A clinic screens patients by calculating body mass index (BMI) from height and
weight, then grouping each patient into a health category.

## Problem Statement

Implement a function in `src/bmi_screening/screening.py` that calculates BMI,
rounds it to two decimal places, and returns the value with its category.

## Concepts Used

- Functions that return multiple values as a tuple
- Arithmetic expressions and rounding
- Conditional classification
- Input validation with `TypeError` and `ValueError`

## Function Signature

```python
def bmi_and_category(weight_kg: float, height_m: float) -> tuple[float, str]:
```

## Sample Input

```python
bmi_and_category(70, 1.75)
bmi_and_category(95, 1.70)
```

## Sample Output

```text
(22.86, 'Normal')
(32.87, 'Obese')
```

## Approach

1. Validate that weight and height are positive, finite numbers.
2. Calculate BMI using `weight_kg / (height_m ** 2)`.
3. Round the BMI to two decimal places.
4. Classify the rounded BMI into Underweight, Normal, Overweight or Obese.
5. Return the BMI and its category as a tuple.

## Categories

| BMI | Category |
|---|---|
| Below 18.5 | Underweight |
| Below 25 | Normal |
| Below 30 | Overweight |
| 30 or above | Obese |

## Important Edge Cases

- A BMI exactly `18.5` is Normal.
- A BMI exactly `25.0` is Overweight.
- A BMI exactly `30.0` is Obese.
- Zero or negative weight and height raise `ValueError`.
- Non-numeric or non-finite values are rejected.
- Very small positive heights still produce a valid calculation.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t04-functions/t04-p02-patient-bmi-screening/src/bmi_screening/screening.py
```
