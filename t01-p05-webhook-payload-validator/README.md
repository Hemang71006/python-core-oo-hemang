# T01-P05: Webhook Payload Validator Using Type Hints

## Topic

Topic 1: Python Syntax, Dynamic Typing and Type Hints

## Industry Scenario

A payment provider sends JSON webhooks. If a field has the wrong type, the
receiver might take the wrong business action, such as issuing a duplicate
refund. The payload should be checked before it is used.

## Problem Statement

Define a `TypedDict` schema for a payment event and write a function that
validates a decoded payload against that schema. The function returns every
validation error in schema field order. An empty list means the payload is
valid.

## Concepts Learned

- `TypedDict` for the expected shape of a dictionary
- `Literal` for exact allowed values
- `NotRequired` for an optional field
- Reading annotations at runtime with `get_type_hints()`
- Inspecting parameterized hints with `get_origin()` and `get_args()`
- Runtime validation and clear error messages
- Why `bool` must not be accepted as an `int` amount

## PaymentEvent Schema

```python
class PaymentEvent(TypedDict):
    event_id: str
    amount: int
    currency: Literal["INR", "USD"]
    metadata: NotRequired[dict[str, str]]
```

- `TypedDict` describes the payload's keys and value types.
- `Literal` restricts `currency` to exactly `"INR"` or `"USD"`.
- `NotRequired` makes `metadata` optional.
- `event_id`, `amount` and `currency` are required.

## Function Signature

```python
def validate(payload: dict[str, object], schema: type[Any]) -> list[str]:
```

## Sample Input

```python
{
    "event_id": 123,
    "amount": "500",
    "currency": "EUR",
}
```

## Expected Validation Errors

```text
[
    "event_id: expected str, got int",
    "amount: expected int, got str",
    "currency: expected one of INR, USD, got EUR",
]
```

## How Validation Works

1. The schema annotations are read at runtime.
2. Each field is checked in the order it appears in the schema.
3. A missing required field is reported; a missing optional field is skipped.
4. Each supplied value is checked against its annotation:
   - `Literal` values must match one of the allowed values.
   - `dict[str, str]` keys and values must both be strings.
   - Simple types such as `str` and `int` are checked with `isinstance`.
5. All errors are collected before returning, so the caller sees every problem
   at once.

A boolean must not be accepted as an integer amount. In Python, `bool` is a
subclass of `int`, so `True` would otherwise pass an `isinstance(value, int)`
check. The validator rejects booleans for `int` fields while still allowing
booleans for fields annotated as `bool`.

## Validation Behavior

- Errors appear in schema field order.
- An empty list means the payload is valid.
- Missing `metadata` is valid.
- Invalid `metadata` keys or values are reported.
- Unsupported currencies are reported with the allowed values.
- The supplied payload is not modified.

## Edge Cases

- A complete valid payment event
- Missing required fields
- Missing optional `metadata`
- Wrong `event_id` type
- `amount` supplied as a string instead of an integer
- `amount` supplied as `True` or `False`
- Unsupported currency such as `"EUR"`
- Invalid `metadata` key or value types
- Several invalid fields in one payload

## Execution

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t01-p05-webhook-payload-validator/src/webhook_validator/validator.py
```
