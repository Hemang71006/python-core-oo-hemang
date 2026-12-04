# Topic 10: Dataclasses

Topic 10 shows how dataclasses remove the boilerplate around small data
records. The assignments move from immutable records, through safe defaults and
validation, to configuration loading and typed event sourcing. Each problem
uses only the Python standard library and focuses on one or two dataclass
features at a time.

## Learning Objectives

After completing this topic, a learner can:

- Declare a record with `@dataclass` and let Python generate `__init__` and
  `__repr__`.
- Make records immutable with `frozen=True`.
- Provide safe per-instance defaults with `field(default_factory=list)`.
- Validate data automatically with `__post_init__()`.
- Compute derived values with properties instead of stored fields.
- Inspect and convert records with `fields()`, `asdict()` and `replace()`.
- Build compact, typed records with `slots=True` and `kw_only=True`.
- Serialize and rebuild typed records with a small registry.

## Dataclass Concepts Covered

- `@dataclass` for concise record definitions.
- `frozen=True` for immutable value objects.
- `field(default_factory=list)` for safe mutable defaults.
- `__post_init__()` for automatic validation.
- Computed properties for derived values.
- `asdict()` for dictionary conversion.
- `fields()` for inspecting valid field names.
- `replace()` for copy-with-changes.
- `slots=True` for memory-efficient, attribute-locked records.
- `kw_only=True` for keyword-only construction.
- Serialization and deserialization with a type registry.

## Problem Overview

| Problem | Difficulty | Key concepts |
| --- | --- | --- |
| P01 — Retail Product Catalog Records | Easy | `@dataclass(frozen=True)`, sorting with a lambda |
| P02 — Patient Record with Safe Defaults | Easy | `field(default_factory=list)`, independent lists |
| P03 — Order with Validated Line Items | Intermediate | `__post_init__()`, computed `total` property |
| P04 — Application Configuration Loader | Intermediate | `fields()`, `asdict()`, `replace()`, `logging` |
| P05 — Event-Sourced Account with Typed Events | Hard | `frozen`, `slots`, `kw_only`, registry, replay |

## Folder Structure

```text
t10-dataclasses/
├── README.md
├── t10-p01-retail-product-catalog-records/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/retail_catalog/
│       ├── __init__.py
│       └── product.py
├── t10-p02-patient-record-with-safe-defaults/
│   └── src/patient_records/patient.py
├── t10-p03-order-with-validated-line-items/
│   └── src/orders/order.py
├── t10-p04-application-configuration-loader/
│   └── src/app_config/config.py
└── t10-p05-event-sourced-account-with-typed-events/
    └── src/event_sourcing/account.py
```

Each problem folder is self-contained and follows the same layout: a `README.md`,
a `pyproject.toml`, a pinned `requirements-dev.txt`, and a `src` package with an
empty `__init__.py` and one implementation module.

## How to Run

Each problem is self-contained and uses only the Python standard library. Open a
terminal in a problem folder and run its module, for example:

```powershell
python src/retail_catalog/product.py
```