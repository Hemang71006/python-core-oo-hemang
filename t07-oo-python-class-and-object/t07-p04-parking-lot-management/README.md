# T07-P04: Parking Lot Management

## Difficulty

Intermediate

## Industry Scenario

A parking facility tracks occupied spaces, issues tickets to drivers and
calculates the fee when a vehicle leaves.

## Problem Statement

Implement `ParkingLot(capacity)` with sequential ticket IDs, a read-only
available-space count and a departure operation that charges Rs. 30 per hour.

## Requirements

- Require a positive integer capacity.
- Return ticket IDs starting at 1 and increasing for each successful park.
- Raise `LotFullError("No free slots")` when the lot is full.
- Charge Rs. 30 per hour when a valid ticket leaves.
- Raise `InvalidTicketError` for unknown or already-used tickets.
- Reject invalid plates and non-positive, non-finite parking durations.
- Keep occupied tickets and slot calculations inside the class.

## Concepts Learned

- Encapsulating a collection of active records
- Read-only properties
- Sequential identifiers
- Custom exceptions and clear exception handling
- Validating before changing object state

## Implementation Explanation

The lot stores occupied ticket IDs in a private dictionary and derives
`available_slots` from its capacity and record count. A ticket is removed only
after the ticket and duration are valid, so failed departures do not free a
space.

## Sample Input

```python
lot = ParkingLot(2)
print(lot.park("TN01AB1234"))
print(lot.park("TN02CD5678"))

try:
    lot.park("TN03EF9999")
except LotFullError as error:
    print(f"{type(error).__name__}: {error}")

print(lot.leave(1, hours=3))
print(lot.available_slots)
```

## Sample Output

```text
1
2
LotFullError: No free slots
90
1
```

## How to Run

From this problem folder:

```powershell
python main.py
```
