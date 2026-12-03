# T05-P01: Signup Form Validators Module

## Industry Scenario

A web store needs to validate signup details before creating a customer account.

## Problem Statement

Create reusable email and password validators, then use them in a signup
function that returns a success flag and clear error codes.

## Concepts Learned

- Importing functions from another module
- Regular expressions for basic email checks
- Reusable validation functions
- Returning structured results with a `TypedDict`

## Important Modules and Functions

- `signup_validation.validators.is_valid_email(text)` checks a basic email
  shape.
- `signup_validation.validators.is_strong_password(text)` checks password
  requirements.
- `signup_validation.signup.signup(email, password)` combines both checks
  without duplicating validation logic.

## Sample Input

```python
signup("asha@x.com", "Passw0rd!")
signup("asha", "abc")
```

## Expected Output

```text
{'ok': True, 'errors': []}
{'ok': False, 'errors': ['invalid_email', 'weak_password']}
```

## Approach

The validators live in `validators.py` so other forms can reuse them.
`signup.py` imports those functions and adds an error code for each failed
check. Email validation checks a practical address shape; it does not attempt
to implement every rule in the email standards.

## Important Edge Cases

- Email matching ignores surrounding whitespace.
- An empty or malformed email is invalid.
- Passwords need at least eight characters, an uppercase letter, a digit, and
  a non-alphanumeric, non-whitespace symbol.
- A password containing spaces alone does not satisfy the symbol requirement.

## How to Run

From this problem folder in PowerShell:

```powershell
$env:PYTHONPATH = "src"
& ..\..\.venv\Scripts\python.exe -c "from signup_validation.signup import signup; print(signup('asha@x.com', 'Passw0rd!')); print(signup('asha', 'abc'))"
```
