# T11-P02: Safe CSV Upload Processing with Clean-up

## Difficulty

Intermediate

## Industry Scenario

Finance teams upload CSV files of payments. One bad row must not stop the
remaining rows, and the uploaded file must always be closed and a temporary
lock file removed, even when processing fails unexpectedly.

## Problem Statement

Process a CSV where each row has `id,amount`. Collect row-level failures as
`(line_number, message)` tuples and keep going. Use `with` to close the file and
`try/finally` to guarantee removal of a temporary lock. Define a custom
`InvalidAmountError`.

## Requirements

- Define a custom `InvalidAmountError`.
- Read the CSV with the standard `csv` module.
- Process rows independently so a bad row does not stop the rest.
- Collect failures as `(line_number, message)` tuples.
- Count successfully processed records and total their amounts.
- Use `with` to guarantee the file is closed.
- Use `try/finally` to guarantee removal of the temporary lock.
- Do not remove a lock that this run did not create.
- Ensure clean-up happens even if an unexpected exception occurs.

## Concepts Learned

- Partial-failure handling: one bad row does not abort the batch.
- Guaranteed resource clean-up with `with` and `try/finally`.
- A custom exception type for a specific validation failure.
- Tracking line numbers so failures point to the exact CSV row.

## Important Exception Types and Functions Used

- `InvalidAmountError` for a non-numeric amount.
- `csv.reader` for parsing rows.
- `Path.touch()` / `Path.unlink(missing_ok=True)` for the temporary lock.

## Sample Input

CSV file contents:

```csv
id,amount
1,100
2,abc
3,300
```

## Expected Output

```python
{
    "processed": 2,
    "failed": [(3, "invalid amount: abc")],
    "total": 400,
}
```

## Implementation Explanation

`process_payments()` creates the lock file only if it does not already exist and
remembers whether it created it. It opens the CSV with `with`, skips the header
(line 1), and enumerates data rows starting at line 2. Each amount is parsed by
`_parse_amount()`, which raises `InvalidAmountError` for non-numeric text; that
error is caught per row and recorded as `(line_number, message)` while the loop
continues. The `finally` block removes the lock only when this run created it,
so clean-up runs on success and on unexpected failure, and a pre-existing lock
is never deleted.

## Important Edge Cases

- The header is line 1, so the first data row is line 2.
- A bad amount is recorded with its line number and processing continues.
- The lock is removed even if an unexpected exception propagates.
- A lock that already existed before the run is left in place.
- File access errors are not silently ignored; they propagate after clean-up.

## How to Run

From this problem folder:

```powershell
python src/csv_upload/processor.py
```