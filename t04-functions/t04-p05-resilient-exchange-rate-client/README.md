# T04-P05: Resilient Exchange-Rate Client

## Industry Scenario

A fintech application calls an unreliable exchange-rate API. Temporary failures
should be retried, and successful rates should be cached to reduce calls and
cost.

## Problem Statement

Implement two decorator factories in `src/exchange_rate/client.py`:

- `retry(times=3)` retries a failing function.
- `ttl_cache(seconds=60)` caches successful results for a limited time.

Both decorators must preserve function metadata and allow test-friendly
injection of the sleep and clock functions.

## Concepts Used

- Decorator factories
- Closures and wrapper functions
- `functools.wraps` for metadata preservation
- Exception handling and retries
- Time-based caching with an injectable clock
- Dependency injection for `sleep` and `clock`

## Decorator Usage

```python
@ttl_cache(seconds=60)
@retry(times=3)
def get_rate(currency: str) -> float:
    ...
```

The factories also accept keyword-only injection points:

```python
retry(times=3, delay=0.0, sleep=time.sleep)
ttl_cache(seconds=60, clock=time.monotonic)
```

`times` is the **total number of attempts**, so `times=3` means one initial
call plus at most two retries.

## Sample Input

```python
# The underlying get_rate fails twice and then returns 83.2.
get_rate("USD")          # first call
# 10 seconds later
get_rate("USD")          # second call
# 60 seconds later
get_rate("USD")          # cache expired; compute again
```

## Sample Output

```text
attempt 1 failed
attempt 2 failed
83.2
cache hit 83.2
underlying calls = 3
after cache expiry 83.2
underlying calls after expiry = 4
```

## Approach

1. `retry` wraps the function in a loop of at most `times` attempts.
2. A failed attempt calls the injected sleep function when another attempt is
   allowed; the last exception is re-raised if every attempt fails.
3. `ttl_cache` builds a cache key from the positional and keyword arguments.
4. A cached result is returned while the entry has not expired.
5. An expired entry is removed, the function is called again, and the new
   successful result is stored.
6. Exceptions are never cached.

Each decorated function gets its own cache dictionary, so unrelated functions
never share cache state.

## Important Edge Cases

- Immediate success uses one underlying call and is cached.
- Failure followed by success returns the successful result.
- When all attempts fail, the final exception is re-raised.
- A cache hit before expiration does not call the underlying function.
- A cache miss after expiration calls the underlying function again.
- Failed calls are not cached.
- Calls with unhashable arguments are not cached.
- Separate decorated functions keep independent cache state.
- Fake clock and sleep functions avoid real waiting in verification.
- Wrapped functions keep their `__name__` and docstring.
- `times` must be at least `1`; `seconds`, `delay` and the injection arguments
  are validated.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t04-functions/t04-p05-resilient-exchange-rate-client/src/exchange_rate/client.py
```
