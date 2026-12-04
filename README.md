# Python Core and Object-Oriented Programming

This repository contains BridgeLabz coursework for learning Python through
small, practical assignments. The coursework is organized by topic and uses
practical scenarios to build programming skills step by step.

## Topic 1: Python Syntax, Dynamic Typing and Type Hints

Topic 1 introduces core Python syntax and progressively applies type hints and
validation to realistic business problems. It covers:

- Variables, basic data types, type conversion and conditional logic.
- Functions, input validation and useful error handling.
- Type hints, including unions, `Literal` and `TypedDict`.
- `Decimal` for accurate financial calculations.
- Runtime validation of structured input.

### Topic 1 Assignments

1. **Electricity Bill by Tariff Slabs** — calculate a progressive bill and
   validate consumption.
2. **Employee Payslip Generator** — calculate salary components and deductions.
3. **Normalizing Vendor Price Feeds** — normalize varied prices using
   `Decimal`.
4. **Type-Safe Courier Rate Calculator** — calculate delivery costs with
   restricted input types.
5. **Webhook Payload Validator** — validate payment event data against a typed
   schema.

Together, these exercises progress from basic calculations to reusable,
type-aware programs that validate real-world input.

## Topic 2: Lists, Tuples, Dictionaries and Sets

Topic 2 explores Python's core collection types and how to select the right
structure for practical problems. It covers:

- Lists for ordered, changeable collections and queue operations.
- Tuples for fixed records such as immutable route coordinates.
- Dictionaries for key-value data, aggregation and lookup.
- Sets for unique values and efficient membership checks.
- `Counter` and `deque` for ranking suggestions and tracking sliding windows.

### Topic 2 Assignments

1. **Hospital OPD Queue Manager** — manage patient registration, emergency
   priority, cancellations and service order.
2. **Delivery Route Waypoints** — analyze immutable coordinate pairs and find
   a route's bounding box.
3. **Multi-Warehouse Stock Consolidation** — merge inventory and identify
   items that need reordering.
4. **Social Network Follow Suggestions** — rank new account suggestions using
   shared follow relationships.
5. **Card Fraud Velocity Detector** — detect transaction velocity and device
   hopping with per-card sliding windows.

Together, these exercises build confidence in choosing and combining
collections to model, process and analyze real-world data.

## Topic 3: Comprehensions

Topic 3 explores comprehensions for filtering, transforming and grouping data,
along with generators for lazy, memory-efficient processing.

### Topic 3 Assignments

1. **In-Stock Product Listing** — filter and transform product records with a
   list comprehension.
2. **Department-wise Salary Revision** — update Engineering employee salaries
   with a dictionary comprehension.
3. **Suspicious IP Extraction from Server Logs** — identify error-producing IP
   addresses with set and dictionary comprehensions.
4. **Cinema Seat Availability Grid** — analyze a two-dimensional seat layout
   with nested comprehensions.
5. **Memory-Efficient Revenue Aggregation** — compare list comprehensions with
   lazy generators for large data sets.

Together, these assignments show how comprehensions make collection processing
expressive and readable, while generators help limit memory use.

## Topic 4: Functions

Topic 4 practices reusable functions, input validation and composing behavior
with closures and decorators. It covers:

- Default and keyword-only arguments, `*args` and `**kwargs`.
- Returning multiple values and validating function inputs.
- Higher-order functions, closures and reusable rule pipelines.
- Decorators, retry behavior, time-to-live caching and dependency injection.

### Topic 4 Assignments

1. **Forex Currency Converter** — convert amounts using default or custom
   rates and an optional fee.
2. **Patient BMI Screening** — calculate BMI and return its health category.
3. **Multi-Channel Alert Dispatcher** — create dispatch records for multiple
   recipients and metadata.
4. **Composable Discount Rules Engine** — create and apply reusable discount
   functions in order.
5. **Resilient Exchange-Rate Client** — add retry and time-limited caching to
   an exchange-rate function.

Together, these exercises show how functions can encapsulate reusable logic
and combine into flexible, testable and resilient programs.

## Topic 5: Python Modules

Topic 5 practices organizing reusable code into modules and packages. It
covers:

- Splitting code into importable modules and packages with clear APIs.
- Using relative imports and a `__main__` guard for command-line programs.
- Loading configured implementations dynamically.
- Preventing circular imports with shared types and type-only imports.

### Topic 5 Assignments

1. **Signup Form Validators Module** — reuse email and password validators in
   a signup workflow.
2. **Logistics Unit Conversion Module** — provide importable conversions and
   a command-line interface.
3. **E-Commerce Toolkit Package Layout** — organize pricing and inventory
   features into a reusable package.
4. **Payment Provider Loader from Configuration** — dynamically load the
   selected provider.
5. **Fixing a Circular Import in a Banking Package** — use shared types or
   type-only imports to keep dependencies safe.

Together, these exercises show how thoughtful module and package design
improves reuse, clarity and import reliability.

## Topic 6: Virtual Environments and pip

Topic 6 covers managing isolated Python environments and reliable
dependencies. It includes:

- Creating virtual environments and installing packages with pip.
- Pinning dependencies and reproducing an installation.
- Separating runtime and development dependencies.
- Diagnosing incompatible package requirements.
- Auditing vulnerabilities and using hash-locked installations.

### Topic 6 Assignments

1. **New Developer Onboarding Environment** — create an isolated environment
   and verify its interpreter and installed packages.
2. **Reproducible Build for Deployment** — capture package versions and
   recreate them in a fresh environment.
3. **Separating Runtime and Developer Dependencies** — define and verify
   production and development installation modes.
4. **Resolving a Dependency Conflict** — identify incompatible requirements
   and select compatible package releases.
5. **Supply-Chain Security Audit and Hash-Locked Install** — audit
   dependencies and verify installations against recorded hashes.

Together, these exercises build skills for repeatable, isolated and safer
Python installations.

## Topic 7: Object-Oriented Python — Classes and Objects

Topic 7 introduces classes that combine data with the behavior that operates
on it. It covers:

- Defining classes, creating objects and encapsulating state.
- Instance attributes versus shared class attributes.
- Read-only properties, class methods and static methods.
- Special methods for object output and operator overloading.
- Custom exceptions and immutable value objects.

### Topic 7 Assignments

1. **Savings Account Basics** — manage a validated account balance with
   deposit and withdrawal rules.
2. **Employee Directory Record** — format employee records with `__str__`
   and `__repr__`.
3. **Shopping Cart with Shared Tax Configuration** — compute cart totals with
   a shared tax rate, a factory method and a static method.
4. **Parking Lot Management** — issue sequential tickets, track free slots
   and charge hourly fees with custom exceptions.
5. **Money Value Object for a Billing System** — build an immutable `Money`
   type using `Decimal` arithmetic and operator overloading.

Together, these exercises show how classes keep state and behavior together,
validate their own data and model real-world entities safely.

## Topic 8: Inheritance

Topic 8 shows how subclasses reuse and specialize the behavior of a base class,
from simple method overriding to cooperative mixins and composition. It covers:

- Base classes, subclasses and method overriding with `super()`.
- Multilevel and multiple inheritance, mixins and cooperative `super()` calls.
- The Method Resolution Order (MRO) and how Python linearizes base classes.
- Composition as an alternative when inheritance leads to class explosion.
- Abstract base classes and the Template Method pattern.

### Topic 8 Assignments

1. **Vehicle Rental Pricing** — price car and bike rentals with a shared base
   calculation and an insurance override.
2. **Payroll for Engineers and Managers** — extend a base salary with a bonus
   percentage or a per-report allowance.
3. **Audit, Timestamp and Soft-Delete Mixins** — combine cooperative mixins
   and inspect the resulting MRO and save order.
4. **Escaping Class Explosion: Alerts via Composition** — compare a subclass
   matrix with composed channel and priority objects.
5. **Insurance Premium Template Method** — keep one premium workflow while
   health and motor policies customize each step.

Together, these exercises show how inheritance shares behavior safely, and how
mixins, MRO, composition and the Template Method guide design decisions.

## Topic 9: Polymorphism

Topic 9 shows how one interface can serve many behaviors, from method
overriding to duck typing, abstract base classes and strategy objects. It
covers:

- Common interfaces and runtime method dispatch.
- Duck typing and the open-closed principle.
- Abstract base classes and factories for extensible output formats.
- The Strategy pattern and composing rules in a deliberate order.
- Registries and decorators that add implementations without editing callers.

### Topic 9 Assignments

1. **Flooring Cost Estimator** — total the area of rectangles, circles and
   triangles through one `area()` interface.
2. **Checkout with Card, UPI and Wallet** — pay through any object that
   provides `pay()` without checking its class.
3. **Report Exporters Using ABC and a Factory** — export rows as CSV, JSON or
   HTML behind an abstract interface.
4. **Airline Dynamic Pricing Strategies** — apply last-minute, early-bird and
   loyalty rules in order.
5. **Multi-Country Tax Calculators** — register tax policies per region and
   reuse the Topic 7 `Money` value object.

Together, these exercises show how a stable interface lets new implementations
join a system without changing the code that uses them.

## Topic 10: Dataclasses

Topic 10 shows how dataclasses remove the boilerplate around small data
records, from immutable values to validated, serializable and typed events. It
covers:

- Declaring records with `@dataclass` and generating `__init__` and `__repr__`.
- Making records immutable with `frozen=True`.
- Providing safe per-instance defaults with `field(default_factory=list)`.
- Validating data automatically with `__post_init__()` and computed properties.
- Inspecting and converting records with `fields()`, `asdict()` and `replace()`.
- Building compact, typed records with `slots=True` and `kw_only=True`.
- Serializing and rebuilding typed records with a small registry.

### Topic 10 Assignments

1. **Retail Product Catalog Records** — model immutable products with a frozen
   dataclass and sort them by price.
2. **Patient Record with Safe Defaults** — give each patient an independent
   allergies list using `field(default_factory=list)`.
3. **Order with Validated Line Items** — validate line items in
   `__post_init__()` and expose a computed `total` property.
4. **Application Configuration Loader** — build a config from a dict with
   `fields()`, `asdict()`, `replace()` and logged warnings.
5. **Event-Sourced Account with Typed Events** — replay frozen, slotted,
   keyword-only events with a type registry.

Together, these exercises show how dataclasses keep small records concise,
immutable when needed, validated on creation and easy to serialize.
