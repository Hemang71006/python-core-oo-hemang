# T11-P01: ATM Withdrawal Flow

## Difficulty

Easy

## Industry Scenario

An ATM must never crash when a customer types letters instead of an amount or
asks for more money than the account holds. Each attempt should produce a short,
friendly message so the customer can correct the input and try again.

## Problem Statement

Write `atm_withdraw(balance, user_input)` that converts the user input into a
withdrawal amount using `try`/`except`/`else`. Catch `ValueError` for
non-numeric input, reject amounts that are not positive, and report insufficient
funds without crashing.

## Requirements

- Accept the current balance and the user input as arguments.
- Convert the user input into a numeric withdrawal amount.
- Use `try`, `except` and `else`.
- Catch `ValueError` for non-numeric input.
- Check whether the amount exceeds the balance.
- Show a friendly insufficient-funds message.
- On success, calculate and show the remaining balance.
- Do not use a bare `except`.

## Concepts Learned

- Catching a specific exception (`ValueError`) instead of a bare `except`.
- Using the `else` block for the success path.
- Turning invalid input into a friendly message.
- Keeping the balance unchanged when a withdrawal is rejected.

## Important Exception Types Used

- `ValueError` is raised by `int()` for non-numeric text and is caught to show
  `Please enter a valid number`.

## Sample Input

```python
atm_withdraw(2000, "500")
atm_withdraw(2000, "abc")
atm_withdraw(2000, "2500")
```

## Expected Output

```text
Dispensed 500. Balance: 1500
Please enter a valid number
Insufficient funds. Balance: 2000
```

## Implementation Explanation

`atm_withdraw()` converts `user_input` with `int()` inside a `try` block. A
`ValueError` is caught and turned into `Please enter a valid number`. The
`else` block runs only when the conversion succeeds: it rejects non-positive
amounts, reports insufficient funds when the amount is larger than the balance,
and otherwise prints the dispensed amount with the new balance. The message is
both printed and returned so callers can reuse it.

## Important Edge Cases

- Zero or negative amounts are rejected with `Amount must be positive`.
- Non-numeric text is rejected with `Please enter a valid number`.
- A rejected withdrawal leaves the balance unchanged.
- Decimals are not supported by this whole-number design and are rejected as
  invalid numbers.

## How to Run

From this problem folder:

```powershell
python src/atm/withdrawal.py
```