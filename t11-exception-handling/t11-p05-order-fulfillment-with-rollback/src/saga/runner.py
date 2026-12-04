"""
Problem: Order Fulfillment with Rollback of Completed Steps
Author: Hemang
Date: 04-12-2026

Run fulfillment steps forward and, on failure, compensate completed steps in
reverse order. A compensation failure is logged and does not stop the rest.
"""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Step:
    """Represent one saga step with an action and a compensation."""

    name: str
    action: Callable[[], None]
    compensate: Callable[[], None]


def run_saga(steps: list[Step]) -> list[str]:
    """Run steps in order, then compensate completed steps in reverse."""
    log: list[str] = []
    completed: list[Step] = []
    failed = False

    for step in steps:
        try:
            step.action()
        except Exception:
            log.append(f"{step.name}:FAILED")
            failed = True
            break
        completed.append(step)
        log.append(f"{step.name}:ok")

    if failed:
        for step in reversed(completed):
            name = getattr(step.compensate, "__name__", "compensate")
            try:
                step.compensate()
            except Exception:
                log.append(f"{name}:FAILED")
            else:
                log.append(f"{name}:ok")

    return log


def ok() -> None:
    """Perform a step action that always succeeds."""


def fail() -> None:
    """Perform a step action that always fails."""
    raise RuntimeError("shipment service unavailable")


def refund() -> None:
    """Compensate charge_card by refunding the payment."""


def release_stock() -> None:
    """Compensate reserve_stock by releasing the reserved items."""


def main() -> None:
    """Run the order fulfillment saga example."""
    steps = [
        Step("reserve_stock", ok, release_stock),
        Step("charge_card", ok, refund),
        Step("create_shipment", fail, ok),
    ]

    print(run_saga(steps))


if __name__ == "__main__":
    main()
