# T02-P05: Card Fraud Velocity Detector

## Industry Scenario

A payments company watches card activity in real time. It flags a card when it
is used too many times in a short period or when it suddenly appears on several
different devices.

## Problem Statement

Implement a function in `src/fraud_detector/detector.py` that processes
transactions in time order and returns the first transaction that breaks each
rule.

- **Velocity:** more than 3 transactions for the same card within 60 seconds.
- **Device hopping:** 3 or more distinct devices for the same card within 10
  minutes.

Return `(txn_id, rule)` for the first break of each rule, where the rule is
`"VELOCITY"` or `"DEVICE_HOPPING"`.

## Concepts Used

- A dictionary of `deque` objects for per-card sliding windows
- `deque.popleft()` to discard old transactions efficiently
- Sets for counting distinct devices in a window
- Tuples for transaction records and result events
- Input validation with `TypeError` and `ValueError`

## Function Signature

```python
def detect_fraud(
    transactions: list[tuple[str, str, str, int]],
) -> list[tuple[str, str]]:
```

## Sample Input

```python
transactions = [
    ("T1", "C1", "D1", 0),
    ("T2", "C1", "D1", 10),
    ("T3", "C1", "D1", 20),
    ("T4", "C1", "D1", 30),
    ("T5", "C2", "D1", 35),
    ("T6", "C2", "D2", 100),
    ("T7", "C2", "D3", 200),
]
```

## Sample Output

```text
[('T4', 'VELOCITY'), ('T7', 'DEVICE_HOPPING')]
```

## Approach

1. Validate every transaction and confirm timestamps are in order.
2. Keep a `deque` of recent timestamps for each card.
3. Remove timestamps older than 60 seconds and flag velocity when more than
   three remain.
4. Keep a `deque` of recent `(timestamp, device)` pairs for each card.
5. Remove pairs older than 10 minutes, build the distinct-device set, and flag
   device hopping when it reaches three devices.
6. Record only the first event for each rule and return the events in order.

## Important Edge Cases

- Exactly 3 transactions in 60 seconds does not break the velocity rule.
- A transaction exactly 60 seconds after the oldest still counts.
- Exactly 3 distinct devices in 10 minutes breaks the device rule.
- A device used again stays a single distinct device.
- Each card has its own independent windows.
- The same transaction can break both rules.
- Out-of-order timestamps, negative timestamps and booleans are rejected.
- Malformed records and empty names are rejected.
- The input list is not modified.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t02-list-tuple-dict-set/t02-p05-card-fraud-velocity-detector/src/fraud_detector/detector.py
```
