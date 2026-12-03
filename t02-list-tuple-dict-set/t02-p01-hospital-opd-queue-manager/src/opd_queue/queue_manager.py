"""Hospital OPD queue manager using a Python list."""

VALID_NAME_OPERATIONS = ("register", "emergency", "cancel")


def process_queue(
    operations: list[tuple[str, ...]],
) -> tuple[list[str], list[str]]:
    """Process OPD operations and return served and waiting patients."""
    waiting: list[str] = []
    served: list[str] = []

    for operation in operations:
        if not isinstance(operation, tuple) or not operation:
            raise ValueError("Each operation must be a non-empty tuple.")

        action = operation[0]
        if not isinstance(action, str):
            raise ValueError("Operation name must be a string.")

        if action == "next":
            if len(operation) != 1:
                raise ValueError("Operation 'next' does not take a name.")
            if waiting:
                served.append(waiting.pop(0))
            continue

        if action not in VALID_NAME_OPERATIONS:
            raise ValueError(f"Unsupported operation: {action!r}")

        if len(operation) != 2:
            raise ValueError(f"Operation {action!r} requires one patient name.")

        patient_name = operation[1]
        if not isinstance(patient_name, str):
            raise ValueError("Patient name must be a string.")

        cleaned_name = patient_name.strip()
        if not cleaned_name:
            raise ValueError("Patient name cannot be empty.")

        if action == "register":
            waiting.append(cleaned_name)
        elif action == "emergency":
            waiting.insert(0, cleaned_name)
        elif cleaned_name in waiting:
            waiting.remove(cleaned_name)

    return served, waiting


def main() -> None:
    """Run the sample operations from the assignment."""
    operations: list[tuple[str, ...]] = [
        ("register", "Ravi"),
        ("register", "Meena"),
        ("emergency", "Kiran"),
        ("next",),
        ("cancel", "Meena"),
        ("next",),
    ]

    served, waiting = process_queue(operations)
    print(f"served = {served}")
    print(f"waiting = {waiting}")


if __name__ == "__main__":
    main()
