# Topic 8: Inheritance

Topic 8 shows how a subclass can reuse and specialize the behavior of a base
class. The assignments move from simple method overriding, through cooperative
mixins and the Method Resolution Order, to the point where composition is a
better choice than inheritance, and finish with the Template Method pattern.

## Learning Objectives

After completing this topic, a learner can:

- Create base classes and extend them with subclasses.
- Override a method and reuse the parent version with `super()`.
- Chain constructors with `super().__init__()`.
- Build multiple inheritance and cooperative mixin designs.
- Read and reason about the Method Resolution Order.
- Decide when composition is better than inheritance.
- Define abstract base classes and apply the Template Method pattern.

## Inheritance and Specialization

Inheritance expresses an "is-a" relationship: a `Car` is a `Vehicle`, so it
inherits the vehicle's data and behavior and adds only what makes it a car.
Specialization means the subclass changes or extends a small part of the parent
instead of rewriting it. Using `super()` keeps that shared logic in one place:
the parent calculates the common part and the subclass adds its own rules on
top.

Inheritance is not always the right tool. When two aspects vary independently
(for example a channel and a priority), separate subclasses for every
combination multiply quickly. Composition models the same idea with objects
that "have-a" collaborator, which keeps classes small and flexible.

## Concepts Covered

- Base classes and subclasses
- Method overriding
- `super()`
- Multilevel inheritance
- Multiple inheritance
- Mixins
- Method Resolution Order (MRO)
- Cooperative inheritance
- Composition versus inheritance
- Abstract classes
- Template Method pattern

## Problem Overview

| Problem | Difficulty | Key concepts |
| --- | --- | --- |
| P01 — Vehicle Rental Pricing | Easy | Base class, subclasses, method overriding, `super()` |
| P02 — Payroll for Engineers and Managers | Intermediate | `super().__init__()`, extending parent behavior |
| P03 — Audit, Timestamp and Soft-Delete Mixins | Hard | Mixins, cooperative `super()`, MRO |
| P04 — Alerts via Composition | Hard | Class explosion, composition versus inheritance |
| P05 — Insurance Premium Template Method | Hard | Abstract classes, Template Method pattern |

## How to Run

Each problem is self-contained and uses only the Python standard library.
Open a terminal in a problem folder and run:

```powershell
python main.py
```

For example, from the repository root:

```powershell
python t08-inheritance/t08-p01-vehicle-rental-pricing/main.py
```
