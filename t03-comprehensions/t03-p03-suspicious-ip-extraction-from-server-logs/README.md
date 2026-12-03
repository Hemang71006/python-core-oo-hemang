# T03-P03: Suspicious IP Extraction from Server Logs

## Industry Scenario

A security analyst reviews server logs to find IP addresses that caused server
errors and needs to know how many errors each address produced.

## Problem Statement

Implement a function in `src/log_analysis/suspicious_ips.py` that parses log
lines, finds requests with HTTP status 500 or above, and returns the sorted
suspicious IP addresses together with their error counts.

## Concepts Used

- Set comprehensions for unique IP addresses
- Dictionary comprehensions for error counts
- String parsing and integer conversion
- `sorted()` for a stable display order
- Input validation with `TypeError` and `ValueError`

## Function Signature

```python
def extract_suspicious_ips(logs: list[str]) -> tuple[list[str], dict[str, int]]:
```

## Sample Input

```python
logs = [
    "10.0.0.1 GET /home 200",
    "10.0.0.2 POST /pay 500",
    "10.0.0.3 GET /cart 502",
    "10.0.0.2 GET /pay 503",
]
```

## Sample Output

```text
ips = ['10.0.0.2', '10.0.0.3']
counts = {'10.0.0.2': 2, '10.0.0.3': 1}
```

## Approach

1. Split each log line into IP, method, path and status fields.
2. Validate that every line has exactly four fields and a status from 100 to
   599.
3. Use a set comprehension to collect unique IPs whose status is 500 or above.
4. Use a dictionary comprehension to count matching errors for each IP.
5. Return the sorted IP list and the counts mapping.

## Important Edge Cases

- An empty log list returns an empty IP list and an empty counts dictionary.
- Logs with only successful requests return no suspicious IPs.
- Status 500 is included while status 499 is not.
- Repeated errors from the same IP are counted correctly.
- Malformed lines (wrong field count, non-numeric status or out-of-range
  status) raise `ValueError`.
- Non-string log entries raise `TypeError`.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t03-comprehensions/t03-p03-suspicious-ip-extraction-from-server-logs/src/log_analysis/suspicious_ips.py
```
