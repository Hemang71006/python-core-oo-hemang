# T05-P02: Logistics Unit Conversion Module

## Industry Scenario

A delivery service receives distances and package weights in metric units but
needs familiar imperial values for route and shipment summaries.

## Problem Statement

Create reusable kilometer-to-mile and kilogram-to-pound conversions. The same
module must support imports and command-line execution with
`python -m logistics.units`.

## Concepts Learned

- Module-level constants
- Importable functions
- The `__main__` execution guard
- Command-line arguments with `argparse`
- Input validation and clear CLI errors

## Important Functions and Constants

- `KM_TO_MILES_FACTOR` and `KG_TO_POUNDS_FACTOR` store conversion factors.
- `km_to_miles(kilometers)` and `kg_to_lb(kilograms)` return values rounded to
  two decimal places.
- `main()` parses the amount and unit and prints the conversion.

## Sample Input

```powershell
python -m logistics.units 5 km
python -m logistics.units 2 kg
```

## Expected Output

```text
3.11 miles
4.41 pounds
```

## Approach

Conversion functions validate finite, non-negative numeric amounts and use
module constants for the factors. `main()` only runs when the module is invoked
as a command, so importing `logistics.units` does not print output.

## Important Edge Cases

- The amount must be a finite, non-negative number.
- The unit must be `km` or `kg`.
- Missing arguments, non-numeric amounts, negative values, and unsupported
  units produce an `argparse` error and a non-zero exit status.
- Importing the module has no command-line side effects.

## How to Run

From this problem folder in PowerShell:

```powershell
$env:PYTHONPATH = "src"
& ..\..\.venv\Scripts\python.exe -m logistics.units 5 km
& ..\..\.venv\Scripts\python.exe -m logistics.units 2 kg
```
