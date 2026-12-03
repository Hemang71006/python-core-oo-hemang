# Topic 5: Python Modules

Topic 5 focuses on organizing code into reusable modules and packages. The
main ideas are:

- **Modules:** Split reusable functions and types into importable files.
- **Packages:** Group related modules into packages and subpackages with a
  clear public API.
- **Import behavior:** Use relative imports within packages and a `__main__`
  guard to keep command-line behavior out of normal imports.
- **Dynamic imports:** Load a configured implementation only when it is
  needed.
- **Circular imports:** Understand dependency cycles and resolve them by
  extracting shared types or using `TYPE_CHECKING` with forward references.

## Topic 5 Problem Overview

### P01 – Signup Form Validators Module

Create reusable email and password validators, then use them in a signup
workflow.

**Concepts:** Module imports, regular expressions, reusable functions and
structured results with `TypedDict`.

**Folder:** `t05-p01-signup-form-validators-module`

### P02 – Logistics Unit Conversion Module

Provide distance and weight conversions through importable functions and a
command-line interface.

**Concepts:** Module constants, a `__main__` guard, `argparse` and input
validation.

**Folder:** `t05-p02-logistics-unit-conversion-module`

### P03 – E-Commerce Toolkit Package Layout

Organize pricing and inventory features into subpackages and expose a small
checkout API.

**Concepts:** Packages, relative imports, public APIs and validation.

**Folder:** `t05-p03-e-commerce-toolkit-package-layout`

### P04 – Payment Provider Loader from Configuration

Load the configured payment provider dynamically and report unsupported
providers clearly.

**Concepts:** `importlib`, lazy imports, protocols and custom exceptions.

**Folder:** `t05-p04-payment-provider-loader-from-configuration`

### P05 – Fixing a Circular Import in a Banking Package

Resolve dependencies between banking modules while keeping runtime imports
safe.

**Concepts:** Shared types, dependency direction, `TYPE_CHECKING` and forward
references.

**Folder:** `t05-p05-fixing-circular-import-in-banking-package`

## Learning Outcome

These assignments demonstrate how to structure maintainable Python projects,
control import-time behavior, load implementations on demand and prevent
circular dependencies from breaking package imports.
