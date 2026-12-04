# T11-P05: Order Fulfillment with Rollback of Completed Steps

## Difficulty

Hard

## Industry Scenario

Fulfilling an order reserves stock, charges the card and creates a shipment. If
shipment creation fails, the customer must be refunded and the reserved stock
released. This is a compensating transaction, the standard answer to failures
across microservices.

## Problem Statement

Implement a simple Saga runner. Each step has a name, an action and a
compensation. On failure, run the compensations of the completed steps in
reverse order and record a log. Compensation failures are logged and do not stop
the remaining compensations.

## Requirements

- Execute steps in the supplied order.
- Record successful steps and the failed step.
- Stop executing forward actions after a failure.
- Run compensations only for successfully completed steps, in reverse order.
- Record each compensation result in the log.
- If a compensation fails, log it and continue the remaining compensations.
- Do not run compensation for the failed action.
- Keep the implementation simple.

## Concepts Learned

- Compensating transactions (the Saga pattern).
- Rolling back completed work in reverse order.
- Isolating failures so one compensation failure does not block the others.
- Recording a clear, ordered log of forward and compensation results.

## Important Exception Types and Functions Used

- A small `Step` dataclass holding `name`, `action` and `compensate`.
- `try`/`except` around each action and each compensation.
- `reversed()` to compensate completed steps last-in-first-out.

## Sample Input

```python
steps = [
    ("reserve_stock", ok),
    ("charge_card", ok),
    ("create_shipment", fail),
]

run_saga(steps)
```

The compensation for `charge_card` is `refund` and the compensation for
`reserve_stock` is `release_stock`.

## Expected Output

```python
[
    "reserve_stock:ok",
    "charge_card:ok",
    "create_shipment:FAILED",
    "refund:ok",
    "release_stock:ok",
]
```

## Implementation Explanation

`run_saga()` walks the steps forward, appending `name:ok` for each success and
`name:FAILED` for the first failure, then stops. It tracks the completed steps
and, when a failure occurred, compensates them with `reversed(completed)` so the
most recent step is undone first. Each compensation is logged by its function
name (`refund:ok`, `release_stock:ok`); a compensation that raises is logged as
`name:FAILED` and the loop continues. The failed step is never compensated
because it was not added to `completed`.

## Important Edge Cases

- Later forward steps do not run after a failure.
- Compensation runs in reverse order of completion.
- A compensation failure does not stop the other compensations.
- The failed action is not compensated.
- When every step succeeds, no compensation runs.

## How to Run

From this problem folder:

```powershell
python src/saga/runner.py
```