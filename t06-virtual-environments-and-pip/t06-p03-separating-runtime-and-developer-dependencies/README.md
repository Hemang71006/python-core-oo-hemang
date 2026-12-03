# T06-P03: Separating Runtime and Developer Dependencies

## Industry Scenario

A production service needs only its runtime libraries. Installing test and
linting tools in production increases the environment size and exposes
unnecessary packages.

## Problem Statement

Declare `requests` as a runtime dependency and `pytest`, `ruff` and `mypy` as
an optional development extra. Demonstrate that a normal installation includes
only runtime dependencies and that installing the `dev` extra adds the tools.

## Concepts Learned

- Runtime dependencies are required when the application runs.
- Optional dependencies are installed only when an extra is requested.
- `pip install .` installs runtime dependencies.
- `pip install ".[dev]"` installs runtime dependencies and the `dev` extra.
- `requirements-dev.txt` contains the pinned coursework quality tools; it is
  separate from the optional package extra in `pyproject.toml`.
- Dedicated environments make dependency presence easy to verify.

## Package and Configuration Structure

```text
pyproject.toml
requirements-dev.txt
src/
└── dependency_groups/
    ├── __init__.py
    └── environment.py
```

`pyproject.toml` declares `requests` under `[project].dependencies` and the
development tools under `[project.optional-dependencies].dev`.
`environment.py` provides:

- `is_installed(module_name)`: check whether a top-level module is available.
- `format_report()`: show runtime and development dependency status.
- `main()`: print the report.

## Sample Input

No program input is required. The installation command selects the desired
environment:

```text
pip install .
```

or:

```text
pip install ".[dev]"
```

## Expected Output

After a normal installation:

```text
requests: installed
development tools:
pytest: not installed
ruff: not installed
mypy: not installed
```

After installing the development extra:

```text
requests: installed
development tools:
pytest: installed
ruff: installed
mypy: installed
```

## Step-by-Step Approach

1. Create a fresh environment for the normal installation.
2. Run `python -m pip install .`. Pip installs the project and its runtime
   dependency, `requests`.
3. Run `python -m dependency_groups.environment` and confirm the three
   development tools are absent.
4. Create another fresh environment.
5. Run `python -m pip install ".[dev]"`. The extra adds `pytest`, `ruff` and
   `mypy` to the runtime installation.
6. Run the report again and confirm that all three tools are present.
7. Keep production installations lean by omitting the optional extra.

## Important Edge Cases

- Run each installation in a fresh environment. Reusing an environment that
  already has developer tools does not prove that `pip install .` excludes
  them.
- `requirements-dev.txt` is for the coursework's pinned quality checks. It is
  not the same as the optional `dev` extra declared in the package metadata.
- The `dev` extra includes the runtime dependency as well as developer tools.
- Use quotes around `".[dev]"` in both PowerShell and Unix shells so the
  brackets are passed to pip.
- Virtual environments should not be committed.

## How to Run the Demonstration

Windows PowerShell, from this problem folder:

```powershell
python -m venv .venv-normal
.\.venv-normal\Scripts\Activate.ps1
python -m pip install .
python -m dependency_groups.environment
deactivate

python -m venv .venv-dev
.\.venv-dev\Scripts\Activate.ps1
python -m pip install ".[dev]"
python -m dependency_groups.environment
deactivate
```

If PowerShell blocks activation, use
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` for that terminal
only.

Linux/macOS, from this problem folder:

```bash
python3 -m venv .venv-normal
source .venv-normal/bin/activate
python -m pip install .
python -m dependency_groups.environment
deactivate

python3 -m venv .venv-dev
source .venv-dev/bin/activate
python -m pip install ".[dev]"
python -m dependency_groups.environment
deactivate
```

The normal environment should report `requests` installed and each developer
tool absent. The development environment should report all four packages
available.
