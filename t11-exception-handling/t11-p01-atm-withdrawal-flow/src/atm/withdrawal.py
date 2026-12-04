"""
Problem: ATM Withdrawal Flow
Author: Hemang
Date: 04-12-2026

Handle an ATM withdrawal with specific exceptions and friendly messages.
Amounts are whole numbers; decimals and non-numeric text are rejected.
"""


def atm_withdraw(balance: int, user_input: str) -> str:
    """Attempt a withdrawal, print a friendly message and return it."""
    try:
        amount = int(user_input)
    except ValueError:
        message = "Please enter a valid number"
    else:
        if amount <= 0:
            message = "Amount must be positive"
        elif amount > balance:
            message = f"Insufficient funds. Balance: {balance}"
        else:
            message = f"Dispensed {amount}. Balance: {balance - amount}"

    print(message)
    return message


def main() -> None:
    """Run the ATM withdrawal example."""
    atm_withdraw(2000, "500")
    atm_withdraw(2000, "abc")
    atm_withdraw(2000, "2500")


if __name__ == "__main__":
    main()
