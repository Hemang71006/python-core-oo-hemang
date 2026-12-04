"""
Problem: Bulk Customer Import with ExceptionGroup
Author: Hemang
Date: 04-12-2026

Validate many customer records, collect every failure and raise one group.
Valid ids are appended to the caller's list so they survive the raised group.
"""

from typing import Any


def import_customers(records: list[dict[str, Any]], imported: list[int]) -> list[int]:
    """Validate records, collect valid ids and raise one ExceptionGroup."""
    value_errors: list[ValueError] = []
    key_errors: list[KeyError] = []

    for record in records:
        if "id" not in record:
            key_errors.append(KeyError("missing id"))
            continue
        record_id = record["id"]
        if "age" not in record:
            key_errors.append(KeyError(f"id {record_id}: missing age"))
            continue
        age = record["age"]
        if not isinstance(age, int) or isinstance(age, bool):
            value_errors.append(ValueError(f"id {record_id}: age must be int"))
            continue
        if age < 0:
            value_errors.append(ValueError(f"id {record_id}: age must be >= 0"))
            continue
        imported.append(record_id)

    errors = [*value_errors, *key_errors]
    if errors:
        raise ExceptionGroup("customer import failed", errors)
    return imported


def main() -> None:
    """Run the bulk customer import example."""
    records: list[dict[str, Any]] = [
        {"id": 1, "age": 30},
        {"id": 2, "age": -5},
        {"id": 3},
        {"id": 4, "age": "x"},
    ]
    imported: list[int] = []
    value_messages: list[str] = []
    key_messages: list[str] = []

    try:
        import_customers(records, imported)
    except* ValueError as value_group:
        value_messages = [str(exc.args[0]) for exc in value_group.exceptions]
    except* KeyError as key_group:
        key_messages = [str(exc.args[0]) for exc in key_group.exceptions]

    print("imported ids:", imported)
    print("ValueError group:", value_messages)
    print("KeyError group:", key_messages)


if __name__ == "__main__":
    main()
