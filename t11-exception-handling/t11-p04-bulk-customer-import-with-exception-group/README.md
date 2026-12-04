# T11-P04: Bulk Customer Import with ExceptionGroup

## Difficulty

Hard

## Industry Scenario

A CRM imports thousands of customer records at once. Users want a single report
that lists every problem, grouped by type, instead of the import stopping at the
first bad record.

## Problem Statement

Validate each record in a list, collect the valid ids and collect every
validation error, then raise one `ExceptionGroup` at the end. Handle the group
with `except*` clauses for `ValueError` and `KeyError` so both error groups are
reported. Requires Python 3.11 or newer (the repository uses Python 3.13).

## Requirements

- Accept a list of customer dictionaries.
- A valid record must contain `id` and `age`.
- Age must be an integer and must not be negative.
- Collect valid customer ids.
- Collect all validation errors instead of stopping at the first one.
- Raise one `ExceptionGroup` after processing all records.
- Use `except* ValueError` and `except* KeyError` to handle the groups.
- Keep the successful ids available when the group is raised.
- Identify the customer id in each message when available.

## Concepts Learned

- Aggregating many failures with `ExceptionGroup`.
- Handling grouped errors with `except*` clauses.
- Keeping partial success (valid ids) available alongside the errors.
- Writing clear, id-specific validation messages.

## Important Exception Types and Functions Used

- `ExceptionGroup` to carry every error at once.
- `except* ValueError` and `except* KeyError` to handle each subgroup.
- `ValueError` for invalid ages and `KeyError` for missing fields.

## Sample Input

```python
records = [
    {"id": 1, "age": 30},
    {"id": 2, "age": -5},
    {"id": 3},
    {"id": 4, "age": "x"},
]

import_customers(records)
```

## Expected Output

```text
imported ids: [1]
ValueError group: ['id 2: age must be >= 0', 'id 4: age must be int']
KeyError group: ['id 3: missing age']
```

## Implementation Explanation

`import_customers()` walks every record and appends valid ids to the `imported`
list supplied by the caller, so partial success survives even when errors are
raised. Missing `id` or `age` produces a `KeyError`; a non-integer or negative
age produces a `ValueError`. After the loop, all collected errors are raised as a
single `ExceptionGroup`. The caller uses `except* ValueError` and
`except* KeyError` to pull out each subgroup and print its messages, then prints
the `imported` ids that were collected before the group was raised.

## Important Edge Cases

- Every bad record is reported, not just the first one.
- Valid ids remain available in `imported` after the group is raised.
- A record missing `age` is reported under the `KeyError` group.
- A non-integer or negative age is reported under the `ValueError` group.
- When there are no errors, the function returns the `imported` list.

## How to Run

From this problem folder:

```powershell
python src/customer_import/importer.py
```