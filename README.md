# python-core-oo-hemang

BridgeLabz Python Core and Object-Oriented Programming assignment repository.
It contains a series of small Python programs that build practical programming
skills step by step. Each problem is separate and has its own README with the
exact sample input, expected output and verification notes.

## Topic 1: Python Syntax, Dynamic Typing and Type Hints

Topic 1 focuses on writing correct Python programs and describing data clearly.
The important ideas are:

- **Syntax and variables:** Python programs are made of statements that store
  values in meaningfully named variables.
- **Dynamic typing:** A variable does not need a declared type; Python decides
  its type from the value at runtime. This is flexible, but it also means bad
  input must be handled deliberately.
- **Basic data types and conversion:** Integers, floats, strings, booleans and
  `None` are common. Values often need conversion, such as turning a string
  price into a numeric value.
- **Conditionals and loops:** Programs make decisions with `if`/`elif`/`else`
  and process collections with loops.
- **Functions:** Named blocks of reusable logic take inputs, return results and
  keep programs easy to read and maintain.
- **Type hints:** Annotations such as `int`, `str` and `float` document what a
  function expects and returns. Static type checkers can catch many mistakes
  before the program runs.
- **Union and Literal types:** A union allows several accepted types, while
  `Literal` allows only specific values, such as `"standard"` or `"express"`.
- **TypedDict:** A `TypedDict` describes the expected keys and value types of a
  dictionary, giving structure to dictionary-based data.
- **Decimal:** Financial programs use `Decimal` instead of binary floats so
  money values stay exact and can be formatted to a fixed number of places.
- **Runtime validation and type checking:** Hints describe expectations;
  validation checks real input against those expectations and reports problems
  clearly instead of failing later.

## Topic 1 Problem Overview

### P01 – Electricity Bill by Tariff Slabs

- **Scenario:** Electricity billing commonly uses progressive slabs, where
  different ranges of units are charged at different rates.
- **What it does:** Reads units consumed, rejects negative values, charges the
  first 100 units at no cost, the next 100 at Rs. 2.50 per unit, and further
  units at Rs. 4.00 per unit, then adds a fixed monthly charge of Rs. 50.
- **Concepts demonstrated:** Variables, constants, conditional statements,
  functions, `TypedDict`, validation and formatted output.
- **Folder:** `t01-p01-electricity-bill-by-tariff-slabs`

### P02 – Employee Payslip Generator

- **Scenario:** An employer prepares a payslip from basic salary and
  percentage-based components.
- **What it does:** Reads the employee name, basic salary, HRA percentage and
  PF percentage, then calculates HRA, gross salary, PF deduction and net pay.
  Empty names and negative values are rejected.
- **Concepts demonstrated:** Arithmetic calculations, functions, `TypedDict`,
  input validation and readable report formatting.
- **Folder:** `t01-p02-employee-payslip-generator`

### P03 – Normalizing Vendor Price Feeds

- **Scenario:** A marketplace receives prices from vendors in inconsistent
  formats: integers, floats, strings with commas and spaces, and missing
  values.
- **What it does:** Converts each accepted value to a `Decimal` with exactly
  two decimal places, removes commas and whitespace from strings, keeps `None`
  as missing, and rejects unsupported or malformed input.
- **Concepts demonstrated:** Union type hints, `Decimal`,
  `Decimal(str(value))`, `quantize()`, `TypeError`/`ValueError` handling and
  the difference between `bool` and `int`.
- **Folder:** `t01-p03-normalizing-vendor-price-feeds`

### P04 – Type-Safe Courier Rate Calculator

- **Scenario:** A courier company wants invalid service names and delivery
  zones to be caught before they reach a shipping calculator.
- **What it does:** Calculates cost from the service type, parcel weight,
  delivery zone and optional insurance. A national zone applies a multiplier,
  and insurance adds two percent. The result is an exact `Decimal`.
- **Concepts demonstrated:** `Literal` type hints, `Decimal` arithmetic,
  constants, functions and static type checking of restricted values.
- **Folder:** `t01-p04-type-safe-courier-rate-calculator`

### P05 – Webhook Payload Validator Using Type Hints

- **Scenario:** A payment provider sends JSON webhooks where incorrect field
  types can cause incorrect business actions such as duplicate refunds.
- **What it does:** Defines a `PaymentEvent` schema and checks a payload against
  it. It reports every error in schema order, accepts a missing optional
  `metadata` field, validates `dict[str, str]` metadata and rejects unsupported
  currencies or wrong field types.
- **Concepts demonstrated:** `TypedDict`, `Literal`, `NotRequired`,
  `get_type_hints()`, `get_origin()`, `get_args()` and runtime validation.
- **Folder:** `t01-p05-webhook-payload-validator`

## Learning Outcome

Together, these five assignments move from simple calculations and decisions to
reusable functions, clear type annotations and schema-driven validation. They
show how to write readable, reusable, type-aware and reliable Python programs
that handle imperfect real-world input without hiding errors.

## Topic 1 Progression

```mermaid
flowchart LR
    A[P01 basic calculations] --> B[P02 reusable functions]
    B --> C[P03 Decimal normalization]
    C --> D[P04 Literal type safety]
    D --> E[P05 structured runtime validation]
```
