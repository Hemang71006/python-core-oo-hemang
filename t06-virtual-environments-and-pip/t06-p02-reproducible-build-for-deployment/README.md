# T06-P02: Reproducible Build for Deployment

## Industry Scenario

An application works on a developer's laptop but fails on the deployment
server. The code is identical; only the installed package versions differ,
because the server resolved dependencies differently at install time.

## Problem Statement

Capture the exact dependency versions of a working environment with
`pip freeze`, write them into a `requirements.txt`, recreate those
dependencies in a brand-new virtual environment, and prove programmatically
that both environments resolve to the same package set.

## Concepts Learned

- `pip freeze` and exact version pins (`package==1.2.3`)
- Why `requirements.txt` records a working dependency set
- Recreating an environment from a lock-style requirements file
- Comparing environments with a portable Python script instead of
  shell-specific process substitution
- Why exact version pinning matters for reproducible deployments

## Important Commands and Files

| Purpose | Windows PowerShell | Linux/macOS |
| --- | --- | --- |
| Create original environment | `python -m venv .venv-original` | `python3 -m venv .venv-original` |
| Activate original | `.\.venv-original\Scripts\Activate.ps1` | `source .venv-original/bin/activate` |
| Record dependencies | `python -m pip freeze \| Out-File requirements.txt` | `python -m pip freeze > requirements.txt` |
| Create recreated environment | `python -m venv .venv-recreated` | `python3 -m venv .venv-recreated` |
| Reinstall from file | `python -m pip install -r requirements.txt` | `python -m pip install -r requirements.txt` |
| Compare both environments | `python src\reproducible_build\compare_envs.py <python-a> <python-b>` | `python src/reproducible_build/compare_envs.py <python-a> <python-b>` |

Files in this folder:

- `requirements.txt` — exact pinned versions captured from the original
  environment.
- `pyproject.toml` — project metadata and Ruff, Black and Mypy settings.
- `requirements-dev.txt` — pinned development tools for the repository.
- `src/reproducible_build/compare_envs.py` — cross-platform script that runs
  `pip freeze` for two interpreters, normalizes the output and exits `0` on a
  match, `1` on a mismatch.

Package structure:

```text
src/
└── reproducible_build/
    ├── __init__.py
    └── compare_envs.py
```

The `.venv-original/` and `.venv-recreated/` folders are local demonstration
environments and are not committed to Git.

## Sample Input

```text
# requirements.txt captured from the original environment
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.20
requests==2.34.2
urllib3==2.8.0
```

## Expected Output

Installing `requirements.txt` into `.venv-recreated` and then comparing:

```text
Match: both environments have the same 5 pins.
```

```text
exit=0
```

If a version differed, the script would list the pins that exist in only one
environment and exit with status `1`.

## Step-by-Step Approach

1. Create `.venv-original` and activate it. This represents the developer's
   known-working environment.
2. Install the application's dependencies (here: `requests`) into it.
3. Run `pip freeze` and save the output to `requirements.txt`. Every line uses
   `name==version`, so nothing can drift later.
4. Create a completely separate environment, `.venv-recreated`. This stands in
   for a fresh deployment server.
5. Activate it and run `pip install -r requirements.txt` to install exactly
   the recorded versions.
6. Run `compare_envs.py` with both interpreter paths. The script executes
   `python -m pip freeze` for each environment, normalizes package-name
   separators and letter case, then compares the pins.
7. Confirm the script prints `Match` and exits with status `0`.
8. Read the results honestly: only a successful comparison proves the
   environments match — never claim equality without running it.

## Important Edge Cases and Common Mistakes

- **Bash-only process substitution** such as `diff <(pip freeze) <(pip freeze)`
  does not work in Windows PowerShell. `compare_envs.py` uses `subprocess`
  instead, so the same command works on both operating systems.
- **Environment-specific packages** such as `pip`, `setuptools` or `wheel` may
  appear in `pip freeze` output on some platforms. This demonstration uses two
  environments created from the same Python version, so no such extras appear;
  if your output contains them, document the difference instead of hiding it.
- **Unpinned dependencies** (`requests` without `==`) let pip pick the newest
  compatible release at install time — exactly how laptop/server drift starts.
- **Editing `requirements.txt` by hand** with guessed versions breaks trust in
  the file. Always regenerate it from a working environment.
- Never commit the environment folders; only the requirements file and the
  source and configuration files belong in Git.

## How to Run the Demonstration

Windows PowerShell, from this problem folder:

```powershell
python -m venv .venv-original
.\.venv-original\Scripts\Activate.ps1
python -m pip install requests
python -m pip freeze | Out-File -Encoding ascii requirements.txt
deactivate

python -m venv .venv-recreated
.\.venv-recreated\Scripts\Activate.ps1
python -m pip install -r requirements.txt
deactivate

python src\reproducible_build\compare_envs.py `
    .\.venv-original\Scripts\python.exe `
    .\.venv-recreated\Scripts\python.exe
echo "exit=$LASTEXITCODE"
```

Linux/macOS, from this problem folder:

```bash
python3 -m venv .venv-original
source .venv-original/bin/activate
python -m pip install requests
python -m pip freeze > requirements.txt
deactivate

python3 -m venv .venv-recreated
source .venv-recreated/bin/activate
python -m pip install -r requirements.txt
deactivate

python src/reproducible_build/compare_envs.py \
    .venv-original/bin/python \
    .venv-recreated/bin/python
echo "exit=$?"
```

The demonstration succeeds when the script prints `Match` and the exit status
is `0`.

## Why Exact Version Pinning Matters

A pin such as `urllib3==2.8.0` freezes one specific build of that package.
Without it, two installs of the same `requirements.txt` made a week apart can
receive different versions, and a breaking change in a transitive dependency
then fails only on the server. Pinning makes the recorded environment the
single source of truth, so every machine reproduces the same, already-tested
dependency set instead of re-resolving it at deploy time.
