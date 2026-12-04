# Topic 7: Object-Oriented Python — Classes and Objects

Topic 7 introduces classes as a way to combine data with the behavior that
operates on it. The assignments progress from simple object state to shared
configuration, properties, custom exceptions and immutable value objects.

## Learning Objectives

After completing this topic, a learner can:

- Define classes and create independent objects.
- Encapsulate state and validate changes through methods.
- Distinguish instance attributes from class attributes.
- Expose computed values through read-only properties.
- Use class methods as factory constructors and static methods for utilities.
- Customize object output and operators with special methods.
- Define and raise custom exceptions for domain errors.
- Create immutable objects with consistent equality and hashing.

## Concepts Covered

- Classes and objects
- Encapsulation
- Instance and class attributes
- Properties
- Class methods
- Static methods
- Special methods
- Custom exceptions
- Immutability
- Operator overloading

## Problem Overview

| Problem | Difficulty | Key concepts |
| --- | --- | --- |
| P01 — Savings Account Basics | Easy | Encapsulation, validation, properties |
| P02 — Employee Directory Record | Easy | Objects, `__str__`, `__repr__` |
| P03 — Shopping Cart with Shared Tax Configuration | Intermediate | Class attributes, instance state, properties, class/static methods |
| P04 — Parking Lot Management | Intermediate | Encapsulation, properties, custom exceptions |
| P05 — Money Value Object for a Billing System | Hard | Immutability, `Decimal`, operator overloading, equality and hashing |

## How to Run

Each problem is self-contained and uses only the Python standard library.
Open a terminal in a problem folder and run:

```powershell
python main.py
```

For example, from the repository root:

```powershell
python t07-oo-python-class-and-object/t07-p01-savings-account-basics/main.py
```
