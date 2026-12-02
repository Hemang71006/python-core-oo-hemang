# Topic 4: Functions

This topic practices reusable Python functions, input validation, and composing
behavior with closures and decorators.

### Learning Objectives

- Use default and keyword-only arguments, `*args`, and `**kwargs`.
- Apply type hints and validate inputs.
- Return multiple values and functions from functions.
- Compose reusable rules and decorators with closures.
- Add retry and TTL caching with injected dependencies.

### Problems

| Problem | Description |
|---|---|
| [P01: Forex Currency Converter](./t04-functions/t04-p01-forex-currency-converter/) | Convert amounts with default or custom rates and an optional fee. |
| [P02: Patient BMI Screening](./t04-functions/t04-p02-patient-bmi-screening/) | Calculate BMI and return its health category. |
| [P03: Multi-Channel Alert Dispatcher](./t04-functions/t04-p03-multi-channel-alert-dispatcher/) | Build dispatch records for multiple recipients and metadata. |
| [P04: Composable Discount Rules Engine](./t04-functions/t04-p04-composable-discount-rules-engine/) | Create and apply reusable discount functions in order. |
| [P05: Resilient Exchange-Rate Client](./t04-functions/t04-p05-resilient-exchange-rate-client/) | Add retry and TTL caching decorators to an exchange-rate function. |

### Python Concepts

Type hints, validation, tuple returns, default and keyword-only arguments,
`*args`, `**kwargs`, higher-order functions, closures, decorators,
`functools.wraps`, dependency injection, and caching.

### Run a Problem

From the repository root, use the shared virtual environment. For example:

```powershell
& .\.venv\Scripts\python.exe t04-functions/t04-p01-forex-currency-converter/src/forex/converter.py
```

Each problem folder contains its own README with sample usage and run details.