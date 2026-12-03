# T05-P05: Fixing a Circular Import in a Banking Package

## Industry Scenario

A banking package has account and transaction modules that need to refer to
each other's concepts. Direct runtime imports can create a circular dependency.

## Problem Statement

Show why two modules that import each other can fail, then demonstrate two
working approaches: extracting shared types and using type-only imports.

## Concepts Learned

- Circular module dependencies
- Shared types and dependency direction
- `typing.TYPE_CHECKING`
- Forward references with postponed annotations
- Runtime-safe package imports

## Package Structure

```text
bank/
├── __init__.py
├── accounts.py
├── transactions.py
├── types.py
└── type_checking/
    ├── __init__.py
    ├── accounts.py
    └── transactions.py
```

## The Circular Import Problem

The failing design gives both modules a top-level runtime import:

```python
# accounts.py
from .transactions import Transaction

class Account:
    ...

# transactions.py
from .accounts import Account

class Transaction:
    ...
```

Importing `accounts` starts importing `transactions` before `Account` has been
defined. `transactions` then tries to import `Account` from a partially
initialized module and fails. The broken pair is shown here as documentation
only; it is not shipped as executable code.

## Solution A: Extract Shared Types

`bank/types.py` owns `AccountId` and `TransactionRecord`. The working
`bank/accounts.py` and `bank/transactions.py` both depend on `bank/types.py`,
not on each other. This gives the package a clear dependency direction:

```text
accounts ─────┐
              ├──> types
transactions ─┘
```

`bank.create_transaction()` creates a shared transaction record, and
`bank.Account.apply_transaction()` applies it to the matching account.

## Solution B: Type-Only Imports

The separate `bank.type_checking` package uses forward-reference annotations
and imports the other class only inside `if TYPE_CHECKING:`. Static type
checkers can follow the relationship, while Python does not execute those
imports at runtime. Both classes can therefore refer to one another in type
annotations without importing each other during initialization.

## Sample Input and Expected Output

```powershell
& ..\..\.venv\Scripts\python.exe -c "import bank.accounts; print('OK')"
```

```text
OK
```

Solution A can be used as follows:

```python
from bank import Account, create_transaction
from bank.types import AccountId

account = Account(AccountId("A-1"))
account.apply_transaction(create_transaction(account.account_id, 25.0))
# 25.0
```

## Preferred Approach

Solution A is preferred for shared domain data because it makes runtime
dependencies explicit and gives both modules one stable source for shared
types. Solution B is useful when modules only need each other's classes for
annotations and moving types into a shared module is not practical.

## Important Edge Cases

- `bank.accounts` imports successfully; the normal package never enters the
  broken state.
- A transaction record must refer to the account that applies it.
- Transaction amounts must be finite and positive.
- Type-only imports do not make the referenced classes available as runtime
  values; use them only for annotations.

## How to Run

From this problem folder in PowerShell:

```powershell
$env:PYTHONPATH = "src"
& ..\..\.venv\Scripts\python.exe -c "import bank.accounts; print('OK')"
& ..\..\.venv\Scripts\python.exe -c "from bank import Account, create_transaction; from bank.types import AccountId; account = Account(AccountId('A-1')); print(account.apply_transaction(create_transaction(account.account_id, 25.0)))"
```
