# T02-P01: Hospital OPD Queue Manager

## Industry Scenario

A hospital outpatient desk registers patients in arrival order. Emergency
patients need to be served first, cancelled patients should leave the waiting
list, and the next patient is served from the front of the queue.

## Problem Statement

Write a function that processes a list of queue operations and returns the
patients who were served and the patients still waiting.

```python
def process_queue(
    operations: list[tuple[str, ...]],
) -> tuple[list[str], list[str]]:
```

## Python Concepts Used

- Python lists as a simple queue
- Tuples for representing each operation
- `append()` to register a patient at the end
- `insert(0, ...)` to place an emergency patient at the front
- `remove()` to cancel a waiting patient
- `pop(0)` to serve the front patient
- Basic input validation with `ValueError`

## Operations

- `("register", name)`: add the patient to the end of the queue.
- `("emergency", name)`: insert the patient at the front of the queue.
- `("cancel", name)`: remove the patient if they are waiting.
- `("next",)`: serve and remove the front patient if the queue is not empty.

Patient names are stripped of surrounding whitespace. An unsupported
operation, a malformed operation tuple, or an empty patient name raises
`ValueError`.

## Sample Input

```python
operations = [
    ("register", "Ravi"),
    ("register", "Meena"),
    ("emergency", "Kiran"),
    ("next",),
    ("cancel", "Meena"),
    ("next",),
]
```

## Expected Output

```text
served = ['Kiran', 'Ravi']
waiting = []
```

## Approach

1. Keep one list for patients who are waiting and one for patients already
   served.
2. Check that each operation has the correct shape before using it.
3. Use list methods to register, prioritise, cancel and serve patients.
4. Return both lists after all operations have been processed.

## Important Edge Cases

- An empty operation list returns no served patients and no waiting patients.
- Calling `next` on an empty queue does nothing.
- Cancelling a patient who is not waiting leaves the queue unchanged.
- Several emergency patients are served in reverse arrival order among
  emergencies.
- Empty or whitespace-only patient names are rejected.
- Unknown operations and malformed operation tuples are rejected.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t02-list-tuple-dict-set/t02-p01-hospital-opd-queue-manager/src/opd_queue/queue_manager.py
```
