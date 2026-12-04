# T10-P05: Event-Sourced Account with Typed Events

## Difficulty

Hard

## Industry Scenario

A banking ledger stores an account's history as an ordered list of events
instead of a single mutable balance. Each event is a small, immutable record
(`Deposited` or `Withdrawn`). The balance is rebuilt by replaying the events in
order, and events can be serialized to dictionaries for storage and rebuilt
later from those dictionaries.

## Problem Statement

Create two frozen event dataclasses, `Deposited` and `Withdrawn`, each with
`account_id` and `amount` and using `slots=True` and `kw_only=True`. Implement
`to_dict()` and `from_dict()` with a type registry, an `UnknownEventError` for
unsupported types, and `replay()` to compute the balance.

## Requirements

- Both event dataclasses use `@dataclass`, `frozen=True`, `slots=True` and
  `kw_only=True` with type hints.
- Implement `to_dict(event)` returning `type`, `account_id` and `amount`.
- Implement `from_dict(data)` that rebuilds the correct event via a type
  registry.
- Provide a simple registry mapping event names to their classes.
- Provide `UnknownEventError` for unsupported event types.
- Implement `replay(events) -> int`; deposits add and withdrawals subtract.
- Reject invalid amounts and document the rule.
- Replay events in order and handle a single account per replay.

## Concepts Learned

- Modeling state as an ordered log of immutable events.
- Combining `frozen`, `slots` and `kw_only` on one dataclass.
- Serializing and deserializing typed events with a registry.
- Raising a custom exception for unknown event types.
- Recomputing state by replaying events in order.

## Important Dataclass Features Used

- `@dataclass(frozen=True, slots=True, kw_only=True)` gives immutable,
  memory-efficient, keyword-only event objects.
- A type registry (`EVENT_TYPES`) maps names to classes for `from_dict()`.

## Sample Input

```python
events = [
    Deposited(account_id="A1", amount=500),
    Withdrawn(account_id="A1", amount=200),
]

print(replay(events))
print([to_dict(event) for event in events])
```

## Expected Output

```text
300
[{'type': 'Deposited', 'account_id': 'A1', 'amount': 500}, {'type': 'Withdrawn', 'account_id': 'A1', 'amount': 200}]
```

## Implementation Explanation

`Deposited` and `Withdrawn` are frozen, slotted, keyword-only dataclasses.
`__post_init__()` rejects a non-positive `amount`, so the validation rule is:
the amount must be a positive integer. `to_dict()` records the class name as
`type` plus the two fields. `from_dict()` looks the `type` up in `EVENT_TYPES`
and rebuilds the matching event, raising `UnknownEventError` for an unknown
name. `replay()` walks the events in order, requires a single `account_id`, and
adds deposits while subtracting withdrawals.

## Important Edge Cases

- Keyword-only construction works; positional arguments are rejected.
- Frozen events reject modification (`FrozenInstanceError`).
- `slots=True` prevents adding arbitrary new attributes.
- `from_dict(to_dict(event))` reconstructs the correct event type.
- Unknown event types raise `UnknownEventError`.
- A non-positive amount raises `ValueError`.
- Replaying events from different accounts raises `ValueError`.

## How to Run

From this problem folder:

```powershell
python src/event_sourcing/account.py
```