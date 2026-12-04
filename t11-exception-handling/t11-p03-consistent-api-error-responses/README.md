# T11-P03: Consistent API Error Responses

## Difficulty

Hard

## Industry Scenario

A public API once leaked database error text to clients and returned a different
error shape from every endpoint. The platform team wants a single error contract:
known application errors map to clear status codes, and unknown errors return a
generic message while the real cause is logged internally.

## Problem Statement

Create an `AppError` base class with subclasses `UserNotFound` (404) and
`ServiceUnavailable` (503). Implement `to_response(exc)` returning
`(status, body)`. Wrap a low-level `TimeoutError` using
`raise ServiceUnavailable(...) from exc`, log the original cause, and never
expose it in the body. Unknown exceptions return a generic 500.

## Requirements

- `UserNotFound` represents HTTP status 404.
- `ServiceUnavailable` represents HTTP status 503.
- Use consistent error codes and messages.
- Implement `to_response(exc) -> tuple[int, dict[str, object]]`.
- Wrap a low-level `TimeoutError` with `raise ... from exc`.
- Log the original cause with the `logging` module.
- Never expose internal exception text in the response body.
- Return a generic 500 for unknown exceptions.

## Concepts Learned

- Building an exception hierarchy with a shared base class.
- Exception chaining with `raise ... from`.
- Logging the original cause while hiding it from clients.
- Returning one consistent response shape for every case.

## Important Exception Types and Functions Used

- `AppError`, `UserNotFound`, `ServiceUnavailable` for known failures.
- `TimeoutError` as the low-level cause that is chained and logged.
- `to_response()` for the single error contract.
- `logging` for recording the original cause safely.

## Sample Input

```python
to_response(UserNotFound(42))
to_response(ServiceUnavailable("orders"))  # raised from TimeoutError
to_response(ValueError("db password is x"))
```

## Expected Output

```text
(404, {'error': {'code': 'USER_NOT_FOUND', 'message': 'User 42 not found'}})
(503, {'error': {'code': 'SERVICE_UNAVAILABLE', 'message': 'orders is unavailable'}})
(500, {'error': {'code': 'INTERNAL', 'message': 'Internal server error'}})
```

The original cause (`database timeout`) is written to the log on stderr and is
never part of any response body.

## Implementation Explanation

`AppError` stores a `status`, a `code` and a `message`; each subclass sets its
own status and code and builds a clear message. `to_response()` checks for
`AppError` and returns its status with a body of the form
`{"error": {"code": ..., "message": ...}}`. For any other exception it logs the
exception with its cause and returns a generic 500, so internal details such as
a database password never reach the client. The example shows a `TimeoutError`
being caught, logged, and re-raised as `ServiceUnavailable("orders")` with
`from exc`, preserving the chain for logs only.

## Important Edge Cases

- Response bodies never contain passwords, paths, or stack traces.
- The original cause is available in logs through the chained exception.
- Known errors keep their specific status; unknown errors become 500.
- Every response uses the same `{"error": {...}}` shape.

## How to Run

From this problem folder:

```powershell
python src/api_errors/responses.py
```