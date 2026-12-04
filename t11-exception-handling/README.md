# Topic 11: Exception Handling

Topic 11 shows how to handle errors deliberately. The assignments move from
catching specific exceptions, through guaranteed clean-up and one error
contract, to grouped errors and compensating transactions. Each problem uses
only the Python standard library and needs Python 3.11 or newer (the repository
uses Python 3.13).

## Learning Objectives

After completing this topic, a learner can:

- Catch specific exceptions with `try`/`except`/`else` instead of a bare
  `except`.
- Guarantee resource clean-up with `with` and `try/finally`.
- Define custom exception types for specific failures.
- Build an exception hierarchy and map it to one response contract.
- Chain exceptions with `raise ... from` and log the original cause safely.
- Aggregate many failures with `ExceptionGroup` and handle them with `except*`.
- Roll back completed work with compensating transactions.

## Exception Handling Concepts Covered

- `try`, `except`, `else` and `finally`.
- Specific exception handling over a bare `except`.
- Custom exception classes.
- Exception chaining using `raise from`.
- Logging errors safely without leaking internals.
- `ExceptionGroup`.
- `except*`.
- Resource clean-up.
- Compensation and rollback.

## Problem Overview

| Problem | Difficulty | Key concepts |
| --- | --- | --- |
| P01 — ATM Withdrawal Flow | Easy | `try`/`except`/`else`, specific `ValueError` |
| P02 — Safe CSV Upload Processing | Intermediate | Partial failure, `with`, `try/finally`, custom error |
| P03 — Consistent API Error Responses | Hard | Exception hierarchy, `raise from`, safe logging |
| P04 — Bulk Customer Import | Hard | `ExceptionGroup`, `except*`, partial success |
| P05 — Order Fulfillment with Rollback | Hard | Compensation, reverse-order rollback, logging |

## Folder Structure

```text
t11-exception-handling/
├── README.md
├── t11-p01-atm-withdrawal-flow/
│   └── src/atm/withdrawal.py
├── t11-p02-safe-csv-upload-processing-with-cleanup/
│   └── src/csv_upload/processor.py
├── t11-p03-consistent-api-error-responses/
│   └── src/api_errors/responses.py
├── t11-p04-bulk-customer-import-with-exception-group/
│   └── src/customer_import/importer.py
└── t11-p05-order-fulfillment-with-rollback/
    └── src/saga/runner.py
```

Each problem folder is self-contained and follows the same layout: a
`README.md`, a `pyproject.toml`, a pinned `requirements-dev.txt`, and a `src`
package with an empty `__init__.py` and one implementation module.

## How to Run

Each problem is self-contained and uses only the Python standard library. Open a
terminal in a problem folder and run its module, for example:

```powershell
python src/atm/withdrawal.py
```