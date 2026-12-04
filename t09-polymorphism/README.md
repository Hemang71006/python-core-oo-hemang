# Topic 9: Polymorphism

Topic 9 shows how one interface can serve many behaviors. The assignments move
from method overriding, through duck typing and abstract base classes, to the
Strategy pattern and a registry of policies. Each problem keeps the calling code
stable while the set of implementations grows.

## Learning Objectives

After completing this topic, a learner can:

- Define a common interface and implement it in several classes.
- Call the same method name on different objects and trust Python to dispatch
  to the right implementation.
- Explain why duck typing makes code easier to extend.
- Apply the open-closed principle in small, practical designs.
- Use abstract base classes and abstract methods to enforce an interface.
- Use a factory to select an implementation at runtime.
- Apply the Strategy pattern and control the order in which rules run.
- Register implementations with a decorator-backed registry.

## Polymorphism in Simple Language

Polymorphism means "many forms". A single call such as `shape.area()` or
`method.pay(amount)` can run different code depending on the object that
receives it. The caller only needs to know the method name, not the class.

Python supports this in two everyday ways:

- **Inheritance and overriding** - subclasses share a base interface and
  replace the method with their own behavior.
- **Duck typing** - any object with the right method can be used, even without
  a shared base class.

Both styles let new implementations join the system without rewriting the code
that uses them. Abstract base classes make the contract explicit, factories
choose between implementations, and strategies compose several interchangeable
rules into one calculation.

## Concepts Covered

- Common interfaces
- Method overriding
- Duck typing
- Open-closed principle
- Abstract base classes
- Factory methods
- Strategy pattern
- Strategy composition
- Registries and decorators

## Problem Overview

| Problem | Difficulty | Key concepts |
| --- | --- | --- |
| P01 — Flooring Cost Estimator | Easy | Common interface, method overriding, runtime dispatch |
| P02 — Checkout with Card, UPI and Wallet | Intermediate | Duck typing, `Protocol`, open-closed principle |
| P03 — Report Exporters Using ABC and a Factory | Hard | Abstract base classes, factory, extensible formats |
| P04 — Airline Dynamic Pricing Strategies | Hard | Strategy pattern, rule composition, ordering |
| P05 — Multi-Country Tax Calculators | Hard | Registry, decorators, `Decimal` money, reuse |

## How to Run

Each problem is self-contained and uses only the Python standard library.
Open a terminal in a problem folder and run:

```powershell
python main.py
```

For example, from the repository root:

```powershell
python t09-polymorphism/t09-p01-flooring-cost-estimator/main.py
```

P05 loads the `Money` class from Topic 7 at a relative path, so keep the
repository structure intact when running it.
