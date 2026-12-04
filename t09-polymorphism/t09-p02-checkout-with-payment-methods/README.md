# T09-P02: Checkout with Card, UPI and Wallet

## Difficulty

Intermediate

## Industry Scenario

A checkout page supports several payment methods. Each method charges its own
fee and applies its own rules, and the checkout flow must keep working when a
new method is added later.

## Problem Statement

Create `CardPayment`, `UpiPayment` and `WalletPayment`, each with
`pay(amount) -> str`. Write `checkout(methods, amount)` using duck typing only,
so it can pay with any object that provides `pay()`.

## Requirements

- Card payments charge a 2% fee and display only the last four digits.
- UPI payments charge no fee and display the UPI ID.
- Wallet payments deduct from the stored balance and reject amounts larger
  than the balance.
- Every payment class implements the same `pay(amount) -> str` interface.
- `checkout()` must not use `isinstance()`, `type()` or class-name checks.
- `checkout()` returns a list of receipt strings.
- Payment amounts must be positive, finite numbers.
- A new payment method must work without changing `checkout()`.

## Concepts Learned

- Duck typing: "if it has `pay()`, it is a payment method"
- Structural typing with `typing.Protocol`
- The open-closed principle: open for extension, closed for modification
- Keeping each payment method responsible for its own rules
- Validating shared input once at the call site

## Implementation Explanation

Each payment class stores only what it needs: the last four card digits, the
UPI ID or the wallet balance. `CardPayment.pay()` calculates the fee,
`UpiPayment.pay()` reports a zero fee and `WalletPayment.pay()` checks the
balance before deducting.

`checkout()` receives a list of payment objects and calls `pay()` on each one:

```python
return [method.pay(payment) for method in methods]
```

There is no `isinstance()` check because Python does not care what the class is
called. It only checks that the object has a `pay` method at the moment of the
call. This is duck typing, and it is what makes `checkout()` closed for
modification: adding a `CryptoPayment` class with the same method requires no
edit to the checkout code.

The `Payable` protocol documents the expected shape for the type checker
without adding a runtime base class, so the classes stay independent.

Amounts are validated once in `_validated_amount()` and each `pay()` method also
validates when called directly, so a wallet can never be charged twice for the
same checkout call.

## Sample Input

```python
methods = [
    CardPayment("1234"),
    UpiPayment("asha@upi"),
    WalletPayment(balance=700),
]

checkout(methods, 500)
```

## Sample Output

```text
[
    'Card ****1234 charged 500.00 (fee 10.00)',
    'UPI asha@upi paid 500.00 (fee 0.00)',
    'Wallet debited 500.00 (balance left 200.00)'
]
```

The card fee is `500 × 2% = 10.00`, and the wallet is left with
`700 - 500 = 200.00`.

## How to Run

From this problem folder:

```powershell
python main.py
```
