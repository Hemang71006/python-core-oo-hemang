"""
Problem: Safe CSV Upload Processing with Clean-up
Author: Hemang
Date: 04-12-2026

Process a payments CSV row by row, collecting bad rows and always cleaning up.
Amounts are whole numbers; a temporary lock is removed only if we created it.
"""

import csv
from pathlib import Path


class InvalidAmountError(Exception):
    """Raised when a CSV amount value is not a valid whole number."""


def _parse_amount(raw: str) -> int:
    """Convert a raw amount string to an int or raise InvalidAmountError."""
    try:
        return int(raw)
    except ValueError:
        raise InvalidAmountError(f"invalid amount: {raw}") from None


def process_payments(file_path: str, lock_path: str) -> dict[str, object]:
    """Process the CSV, closing the file and removing a lock we created."""
    processed = 0
    failed: list[tuple[int, str]] = []
    total = 0
    lock = Path(lock_path)
    created_lock = False

    try:
        # Only remove the lock if this run created it.
        if not lock.exists():
            lock.touch()
            created_lock = True

        with open(file_path, newline="", encoding="utf-8") as handle:
            reader = csv.reader(handle)
            next(reader, None)  # header is line 1
            for line_number, row in enumerate(reader, start=2):
                raw_amount = row[1] if len(row) > 1 else ""
                try:
                    amount = _parse_amount(raw_amount)
                except InvalidAmountError as error:
                    failed.append((line_number, str(error)))
                    continue
                processed += 1
                total += amount
    finally:
        # Guaranteed clean-up, even if an unexpected error propagates.
        if created_lock:
            lock.unlink(missing_ok=True)

    return {"processed": processed, "failed": failed, "total": total}


def main() -> None:
    """Run the CSV upload processing example."""
    file_path = "payments.csv"
    lock_path = "payments.lock"
    sample = "id,amount\n1,100\n2,abc\n3,300\n"

    with open(file_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(sample)

    try:
        result = process_payments(file_path, lock_path)
        print(result)
    finally:
        Path(file_path).unlink(missing_ok=True)


if __name__ == "__main__":
    main()
