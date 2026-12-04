"""
Problem: Event-Sourced Account with Typed Events
Author: Hemang
Date: 04-12-2026

Model a bank account as a replay of typed deposit and withdrawal events.
Amounts must be positive integers; replay handles a single account at a time.
"""

from dataclasses import dataclass
from typing import Any, TypeAlias


@dataclass(frozen=True, slots=True, kw_only=True)
class Deposited:
    """Represent a deposit event for an account."""

    account_id: str
    amount: int

    def __post_init__(self) -> None:
        """Reject a non-positive deposit amount."""
        if self.amount <= 0:
            raise ValueError("amount must be positive")


@dataclass(frozen=True, slots=True, kw_only=True)
class Withdrawn:
    """Represent a withdrawal event for an account."""

    account_id: str
    amount: int

    def __post_init__(self) -> None:
        """Reject a non-positive withdrawal amount."""
        if self.amount <= 0:
            raise ValueError("amount must be positive")


AccountEvent: TypeAlias = Deposited | Withdrawn


class UnknownEventError(Exception):
    """Raised when an event type is not supported."""


# Registry mapping event names to their classes.
EVENT_TYPES: dict[str, type[AccountEvent]] = {
    "Deposited": Deposited,
    "Withdrawn": Withdrawn,
}


def to_dict(event: AccountEvent) -> dict[str, object]:
    """Serialize an event to a plain dictionary."""
    return {
        "type": type(event).__name__,
        "account_id": event.account_id,
        "amount": event.amount,
    }


def from_dict(data: dict[str, Any]) -> AccountEvent:
    """Rebuild the correct event from a dictionary using the type registry."""
    event_type = data["type"]
    if event_type not in EVENT_TYPES:
        raise UnknownEventError(f"unsupported event type: {event_type}")
    event_class = EVENT_TYPES[event_type]
    return event_class(account_id=data["account_id"], amount=data["amount"])


def replay(events: list[AccountEvent]) -> int:
    """Replay events in order and return the balance for a single account."""
    balance = 0
    account_id: str | None = None
    for event in events:
        if account_id is None:
            account_id = event.account_id
        elif event.account_id != account_id:
            raise ValueError("replay must use a single account")
        if isinstance(event, Deposited):
            balance += event.amount
        else:
            balance -= event.amount
    return balance


def main() -> None:
    """Run the event-sourced account example."""
    events: list[AccountEvent] = [
        Deposited(account_id="A1", amount=500),
        Withdrawn(account_id="A1", amount=200),
    ]

    print(replay(events))
    print([to_dict(event) for event in events])


if __name__ == "__main__":
    main()
