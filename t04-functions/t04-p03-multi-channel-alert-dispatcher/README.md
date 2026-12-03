# T04-P03: Multi-Channel Alert Dispatcher

## Industry Scenario

An operations platform sends the same alert to several on-call recipients over
a channel such as SMS or email, with a priority and extra routing details.

## Problem Statement

Implement a function in `src/alert_dispatch/dispatcher.py` that builds one
dispatch record per recipient. Each record keeps the channel, recipient,
message, priority and all extra metadata supplied by the caller.

## Concepts Used

- Variable positional arguments with `*recipients`
- Keyword-only arguments
- Variable keyword arguments with `**metadata`
- Copying metadata safely into every record
- Input validation with `TypeError` and `ValueError`

## Function Signature

```python
def notify(
    channel: str,
    message: str,
    *recipients: str,
    priority: str = "normal",
    **metadata: object,
) -> list[dict[str, object]]:
```

## Sample Input

```python
notify(
    "sms",
    "Server down",
    "ops1",
    "ops2",
    priority="high",
    region="south",
)
```

## Sample Output

```python
[
    {
        "channel": "sms",
        "to": "ops1",
        "msg": "Server down",
        "priority": "high",
        "region": "south",
    },
    {
        "channel": "sms",
        "to": "ops2",
        "msg": "Server down",
        "priority": "high",
        "region": "south",
    },
]
```

## Approach

1. Validate the channel, message and priority.
2. Validate every recipient.
3. Reject metadata keys that would overwrite the required record fields.
4. Create one record per recipient with the required fields.
5. Deep-copy the metadata into each record so records stay independent.

## Important Edge Cases

- No recipients returns an empty list.
- One recipient returns a single record.
- The default priority is `"normal"`.
- Multiple metadata fields are included in every record.
- Mutating the metadata of one record does not change another record.
- Empty channel, message or recipient values raise `ValueError`.
- Non-string channel, message, priority or recipient values raise `TypeError`.
- Metadata keys `channel`, `to`, `msg` and `priority` are reserved.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t04-functions/t04-p03-multi-channel-alert-dispatcher/src/alert_dispatch/dispatcher.py
```
