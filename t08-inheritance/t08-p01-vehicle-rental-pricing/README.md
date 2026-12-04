# T08-P01: Vehicle Rental Pricing

## Difficulty

Easy

## Industry Scenario

A rental company offers cars and bikes. Cars need mandatory insurance for
every rental day, while bikes do not. The pricing rules are mostly shared, so
the company wants one base implementation that each vehicle type extends.

## Problem Statement

Create a base class `Vehicle(name, daily_rate)` with a `rent_cost(days)`
method. Create a `Car` subclass that adds mandatory insurance and a `Bike`
subclass that does not. Use inheritance and method overriding so the shared
daily-rate calculation is written only once.

## Requirements

- Car daily rate is Rs. 2,000 and car insurance is Rs. 300 per day.
- Bike daily rate is Rs. 500 and bikes have no insurance charge.
- `Vehicle.rent_cost()` calculates `daily_rate * days`.
- `Car.rent_cost()` reuses the parent calculation and adds the insurance.
- Reject zero, negative and non-numeric rental days.
- Keep the shared logic in the parent class and override only what differs.

## Concepts Learned

- Base classes and subclasses
- Method overriding
- Reusing parent behavior with `super()`
- Constructor chaining with `super().__init__()`
- Input validation in the parent class

## Implementation Explanation

`Vehicle` validates the name and daily rate and stores them as private
attributes exposed through read-only properties. Its `rent_cost()` validates
the number of rental days and returns `daily_rate * days`.

`Car` passes its fixed daily rate of Rs. 2,000 to the parent constructor and
overrides `rent_cost()` to call `super().rent_cost(days)` before adding
Rs. 300 per day for insurance. `Bike` only supplies its own daily rate of
Rs. 500, so it inherits the parent calculation unchanged and therefore never
adds an insurance charge.

Because `Car.rent_cost()` calls `super()` first, an invalid number of days is
rejected by the parent before any insurance amount is added.

## Sample Input

```python
print(Car("Swift").rent_cost(3))
print(Bike("Splendor").rent_cost(3))
```

## Sample Output

```text
6900
1500
```

Car: `(2000 * 3) + (300 * 3)` = `6000 + 900` = `6900`.

Bike: `500 * 3` = `1500`.

## How to Run

From this problem folder:

```powershell
python main.py
```
