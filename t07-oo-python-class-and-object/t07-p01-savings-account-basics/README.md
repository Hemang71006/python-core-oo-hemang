# T07-P01: Savings Account Basics

## Difficulty

Easy

## Industry Scenario

A banking application needs each customer's savings account to manage its own
balance and prevent invalid deposits or withdrawals.

## Problem Statement

Create an `Account` class with an owner and balance. Provide deposit and
withdrawal methods that validate amounts and prevent the balance from becoming
negative.

## Requirements

- Reject zero or negative deposit and withdrawal amounts with `ValueError`.
- Reject a withdrawal larger than the current balance with
  `ValueError("Insufficient balance")`.
- Update the balance only after validation.
- Keep balance changes inside the class and expose the balance as a read-only
  property.

## Concepts Learned

- Defining a class and creating an object
- Encapsulating mutable state
- Validating method arguments
- Using a read-only property

## Implementation Explanation

The account stores its balance in `_balance`. `deposit()` and `withdraw()`
validate a finite positive amount before changing it. The `balance` property
allows callers to inspect the current value without assigning to it directly.

## Sample Input

```python
account = Account("Asha", 1000)
account.deposit(500)
account.withdraw(200)
print(account.balance)

try:
    account.withdraw(5000)
except ValueError as error:
    print(f"ValueError: {error}")
```

## Sample Output

```text
1300
ValueError: Insufficient balance
```

## How to Run

From this problem folder:

```powershell
python main.py
```
