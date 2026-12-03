# T05-P04: Payment Provider Loader from Configuration

## Industry Scenario

An online store supports multiple payment services but should load only the
provider selected for a transaction.

## Problem Statement

Create a loader that dynamically imports a configured payment provider. Unknown
names must raise a clear custom exception that lists supported providers.

## Concepts Learned

- Dynamic imports with `importlib.import_module`
- Protocols for a shared provider interface
- Lazy module loading
- Custom exceptions

## Package Structure

```text
payments/
├── __init__.py
├── loader.py
└── providers/
    ├── __init__.py
    ├── razorpay.py
    └── stripe.py
```

## Important Functions and Exceptions

- `payments.get_provider(name)` returns the selected provider module.
- Each provider exposes `charge(amount)`, returning a confirmation string.
- `ProviderNotFoundError` reports an unknown provider and lists valid names.

## Sample Input

```python
from payments import get_provider

print(get_provider("razorpay").charge(500))
```

## Expected Output

```text
Charged 500 via razorpay
```

For an unknown name:

```text
'paypal' not found. Available: razorpay, stripe
```

## Approach

The loader checks the configured name against the supported names, then imports
only that provider module. Its `PaymentProvider` protocol describes the
interface without importing provider implementations. Importing `payments` or
`payments.loader` does not load either provider.

## Important Edge Cases

- Provider names are case-insensitive and surrounding whitespace is ignored.
- An unknown name raises `ProviderNotFoundError` and lists available providers.
- Importing the loader does not import provider implementations.
- Provider import errors are allowed to surface instead of being hidden.

## How to Run

From this problem folder in PowerShell:

```powershell
$env:PYTHONPATH = "src"
& ..\..\.venv\Scripts\python.exe -c "from payments import get_provider; print(get_provider('razorpay').charge(500))"
```
