"""Detect card fraud using sliding windows over transaction history."""

from collections import deque

VELOCITY_LIMIT = 3
VELOCITY_WINDOW_SECONDS = 60
DEVICE_LIMIT = 3
DEVICE_WINDOW_SECONDS = 600


def _validate_transactions(
    transactions: list[tuple[str, str, str, int]],
) -> list[tuple[str, str, str, int]]:
    """Return a validated copy of the transaction list.

    Args:
        transactions: Transactions as ``(txn_id, card, device, timestamp)``.

    Returns:
        A new list containing the same transactions.

    Raises:
        TypeError: If the container or a timestamp has the wrong type.
        ValueError: If a transaction shape, name or timestamp is invalid, or
            the transactions are not in time order.
    """
    if not isinstance(transactions, list):
        raise TypeError("transactions must be a list.")

    validated: list[tuple[str, str, str, int]] = []
    previous_time: int | None = None
    for position, transaction in enumerate(transactions, start=1):
        if not isinstance(transaction, tuple) or len(transaction) != 4:
            raise ValueError(f"Transaction {position} must be a 4-item tuple.")

        txn_id, card, device, timestamp = transaction
        for label, value in (
            ("txn_id", txn_id),
            ("card", card),
            ("device", device),
        ):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"Transaction {position} has an invalid {label}: {value!r}"
                )

        if isinstance(timestamp, bool) or not isinstance(timestamp, int):
            raise TypeError(f"Transaction {position} timestamp must be an int.")
        if timestamp < 0:
            raise ValueError(f"Transaction {position} timestamp cannot be negative.")
        if previous_time is not None and timestamp < previous_time:
            raise ValueError("Transactions must be in time order.")

        previous_time = timestamp
        validated.append((txn_id, card, device, timestamp))

    return validated


def detect_fraud(
    transactions: list[tuple[str, str, str, int]],
) -> list[tuple[str, str]]:
    """Return the first transaction that breaks each fraud rule.

    The velocity rule is broken when a card makes more than three
    transactions within 60 seconds. The device-hopping rule is broken when a
    card uses three or more distinct devices within 10 minutes. Windows are
    inclusive of their boundary.

    Args:
        transactions: Transactions as ``(txn_id, card, device, timestamp)``
            in non-decreasing timestamp order.

    Returns:
        The first ``(txn_id, rule)`` event for each broken rule, in the order
        the events occurred. Rules are ``"VELOCITY"`` and
        ``"DEVICE_HOPPING"``.

    Raises:
        TypeError: If the container or a timestamp has the wrong type.
        ValueError: If a transaction is invalid or out of time order.
    """
    validated = _validate_transactions(transactions)

    recent_times: dict[str, deque[int]] = {}
    recent_devices: dict[str, deque[tuple[int, str]]] = {}
    events: list[tuple[str, str]] = []
    velocity_flagged = False
    device_flagged = False

    for txn_id, card, device, timestamp in validated:
        times = recent_times.setdefault(card, deque())
        while times and timestamp - times[0] > VELOCITY_WINDOW_SECONDS:
            times.popleft()
        times.append(timestamp)
        if not velocity_flagged and len(times) > VELOCITY_LIMIT:
            events.append((txn_id, "VELOCITY"))
            velocity_flagged = True

        devices = recent_devices.setdefault(card, deque())
        while devices and timestamp - devices[0][0] > DEVICE_WINDOW_SECONDS:
            devices.popleft()
        devices.append((timestamp, device))
        if not device_flagged:
            distinct_devices = {seen for _, seen in devices}
            if len(distinct_devices) >= DEVICE_LIMIT:
                events.append((txn_id, "DEVICE_HOPPING"))
                device_flagged = True

    return events


def main() -> None:
    """Run the workbook sample and display the fraud events."""
    transactions = [
        ("T1", "C1", "D1", 0),
        ("T2", "C1", "D1", 10),
        ("T3", "C1", "D1", 20),
        ("T4", "C1", "D1", 30),
        ("T5", "C2", "D1", 35),
        ("T6", "C2", "D2", 100),
        ("T7", "C2", "D3", 200),
    ]

    print(detect_fraud(transactions))


if __name__ == "__main__":
    main()
