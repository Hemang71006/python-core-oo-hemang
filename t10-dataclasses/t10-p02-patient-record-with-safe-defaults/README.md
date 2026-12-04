# T10-P02: Patient Record with Safe Defaults

## Difficulty

Easy

## Industry Scenario

A hospital registration module creates a `Patient` record for every new
admission. Most patients have no recorded allergies, so the record must start
with an empty allergies list. Each patient needs their own list, otherwise one
patient's allergy would leak into every other record.

## Problem Statement

Create a `Patient` dataclass with `name`, `age` and `allergies` fields. Use
`field(default_factory=list)` for `allergies` so each patient gets an
independent list, then prove that two patients do not share the same list.

## Requirements

- Use `@dataclass`.
- Use `field(default_factory=list)` for `allergies`.
- Do not use `allergies=[]` as a mutable default.
- Prove that two `Patient` objects have separate allergy lists.
- Keep the implementation simple.

## Concepts Learned

- Declaring a record with `@dataclass`.
- Providing a safe default for a mutable field with `field(default_factory=...)`.
- Why a shared mutable default (`allergies=[]`) is a bug.
- Reading the generated `repr` of a dataclass.

## Important Dataclass Features Used

- `field(default_factory=list)` builds a fresh list for each instance, so
  instances never share mutable state.

## Sample Input

```python
p1 = Patient("Asha", 34)
p1.allergies.append("penicillin")

p2 = Patient("Ravi", 41)

print(p1)
print(p2.allergies)
```

## Expected Output

```text
Patient(name='Asha', age=34, allergies=['penicillin'])
[]
```

## Implementation Explanation

`Patient` is a plain dataclass. The `allergies` field uses
`field(default_factory=list)`, so Python calls `list()` once per instance and
each patient owns a distinct list. Adding `"penicillin"` to `p1` leaves `p2`
with its own empty list, which the printed output confirms.

## Important Edge Cases

- Two patients created without allergies never share the same list object.
- Appending to one patient's list does not affect any other patient.

## How to Run

From this problem folder:

```powershell
python src/patient_records/patient.py
```