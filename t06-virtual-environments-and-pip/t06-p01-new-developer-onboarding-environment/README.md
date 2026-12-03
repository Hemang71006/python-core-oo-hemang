# T06-P01: New Developer Onboarding Environment

## Industry Scenario

A new developer installs packages with `pip` directly into the shared system
Python. One of those packages upgrades a library that another project depended
on, and that project suddenly breaks. The company now requires every project to
run inside its own virtual environment.

## Problem Statement

Create an isolated virtual environment for this project, install `requests`
inside it, prove that the environment is really being used, inspect the
installed packages and the interpreter path, and understand how to leave the
environment safely.

## Concepts Learned

- What a virtual environment is and why projects need their own copy of Python
  packages
- Creating an environment with `python -m venv`
- Activating and deactivating an environment on Windows PowerShell and on
  Linux/macOS
- Installing packages with `pip` so they land only inside the environment
- Proving which interpreter is active with `sys.executable`
- Listing installed packages with `pip list`
- Finding the interpreter path with `where.exe` (Windows) and `which` (Linux/
  macOS)

## Important Commands and Files

| Purpose | Windows PowerShell | Linux/macOS |
| --- | --- | --- |
| Create environment | `python -m venv .venv-onboarding` | `python3 -m venv .venv-onboarding` |
| Activate | `.\.venv-onboarding\Scripts\Activate.ps1` | `source .venv-onboarding/bin/activate` |
| Install package | `python -m pip install requests` | `python -m pip install requests` |
| List packages | `python -m pip list` | `python -m pip list` |
| Show interpreter path | `where.exe python` | `which python` |
| Run the check script | `python src\onboarding_environment\check.py` | `python src/onboarding_environment/check.py` |
| Deactivate | `deactivate` | `deactivate` |

Files in this folder:

- `pyproject.toml` — project metadata and Ruff, Black and Mypy settings.
- `requirements-dev.txt` — pinned development tools for the repository.
- `src/onboarding_environment/check.py` — small script that prints the active
  interpreter path, its version, whether it runs inside a virtual environment
  and whether `requests` is installed.

Package structure:

```text
src/
└── onboarding_environment/
    ├── __init__.py
    └── check.py
```

The environment directory `.venv-onboarding/` is created by the command above
and is ignored by Git. It must never be committed.

## Sample Input

There is no program input. The "input" is the sequence of shell commands run in
this problem folder:

```powershell
python -m venv .venv-onboarding
.\.venv-onboarding\Scripts\Activate.ps1
python -m pip install requests
python src\onboarding_environment\check.py
python -m pip list
where.exe python
deactivate
```

## Expected Output

Creating the interpreter path after activation should point inside the
environment:

```text
# Windows
project\.venv-onboarding\Scripts\python.exe

# Linux/macOS (inside a project folder such as /home/asha/project)
/home/asha/project/.venv-onboarding/bin/python
```

`python -m pip list` inside the environment shows `requests` and its
dependencies:

```text
Package            Version
------------------ ----------
certifi            2026.11.20
charset-normalizer 3.5.3
idna               3.20
pip                26.3
requests           2.34.2
urllib3            2.8.0
```

`where.exe python` (Windows) or `which python` (Linux/macOS) prints the
environment's interpreter first, before any system interpreter:

```text
project\.venv-onboarding\Scripts\python.exe
C:\Users\<user>\...\python.exe        (Windows only, the system copy)
```

After `deactivate`, `sys.executable` points back to the system Python, which
proves the environment was really active before.

`python src\onboarding_environment\check.py` (Windows) or
`python src/onboarding_environment/check.py` (Linux/macOS) summarizes the proof:

```text
executable: project\.venv-onboarding\Scripts\python.exe
version: 3.13.18
virtual environment: yes
requests installed: yes
```

## Step-by-Step Approach

1. Open a terminal in this problem folder.
2. Create the environment: `python -m venv .venv-onboarding`. This builds a
   private `Scripts/` (Windows) or `bin/` (Linux/macOS) folder with its own
   interpreter and its own `pip`.
3. Activate it.
   - Windows PowerShell: `.\.venv-onboarding\Scripts\Activate.ps1`
   - Linux/macOS: `source .venv-onboarding/bin/activate`
   The prompt normally gains a `(.venv-onboarding)` prefix.
4. Confirm which interpreter is active:
   `python -c "import sys; print(sys.executable)"`. The printed path must be
   inside `.venv-onboarding`.
5. Install `requests` with `python -m pip install requests`. Using
   `python -m pip` guarantees the environment's own pip is used.
6. Run `python src\onboarding_environment\check.py`. It must report
   `virtual environment: yes` and `requests installed: yes`.
7. List the installed packages with `python -m pip list` and confirm `requests`
   appears.
8. Show the interpreter path with `where.exe python` on Windows or
   `which python` on Linux/macOS.
9. Type `deactivate` to leave the environment and verify that the prompt and
   interpreter path return to normal.

## Important Edge Cases and Common Mistakes

- Running `pip install requests` while the environment is **not** activated
  installs into the system Python and can break other projects — the exact
  mistake this assignment prevents.
- On Windows PowerShell, activation may be blocked by the execution policy. If
  `.\.venv-onboarding\Scripts\Activate.ps1` is refused, run PowerShell with
  `powershell -ExecutionPolicy Bypass` or use
  `.\.venv-onboarding\Scripts\python.exe` directly.
- On Linux/macOS the activation script lives in `bin/`, not `Scripts/`. Use
  `source`, because executing `activate` directly starts a new shell that does
  not affect the current one.
- Never commit the environment folder. Git tracks only the commands used to
  recreate it.
- Each project gets its own environment because packages installed for one
  project must not silently change the versions another project relies on.

## How to Run the Demonstration

Windows PowerShell, from this problem folder:

```powershell
python -m venv .venv-onboarding
.\.venv-onboarding\Scripts\Activate.ps1
python -m pip install requests
python src\onboarding_environment\check.py
python -m pip list
where.exe python
python -c "import requests; print(requests.__version__)"
deactivate
```

Linux/macOS, from this problem folder:

```bash
python3 -m venv .venv-onboarding
source .venv-onboarding/bin/activate
python -m pip install requests
python src/onboarding_environment/check.py
python -m pip list
which python
python -c "import requests; print(requests.__version__)"
deactivate
```

The demonstration succeeds when `check.py` reports `virtual environment: yes`
and `requests installed: yes`, the interpreter path is inside
`.venv-onboarding`, `requests` is listed by `pip list`, and `deactivate`
returns the shell to the system Python.
