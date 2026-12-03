# T06-P04: Resolving a Dependency Conflict

## Industry Scenario

An application uses two vendor SDKs. One supports only `urllib3` 1.x, while
the other requires `urllib3` 2.x. Installing both cannot satisfy both
requirements at once.

## Problem Statement

Build two local SDK distributions with incompatible requirements, reproduce
the broken environment, inspect `pip check`, and resolve the conflict by
publishing a compatibility update to the legacy SDK.

## Concepts Learned

- Package metadata declares dependency constraints.
- `urllib3<2` and `urllib3>=2` have no common version.
- A constraints file cannot override two contradictory package requirements.
- `pip check` reports installed dependency conflicts.
- A package that supports the new dependency must update its declared
  requirement before both SDKs can be installed together.

## Package and Module Structure

```text
pyproject.toml
requirements-dev.txt
src/dependency_conflict/
├── __init__.py
└── report.py
packages/
├── legacy-sdk/                 # 1.0.0, urllib3<2
├── legacy-sdk-compatible/      # 1.0.1, urllib3>=2,<3
└── modern-sdk/                 # 1.0.0, urllib3>=2
```

The local SDK packages each contain a `pyproject.toml` and a source package.
`report.py` prints the installed versions of both SDKs and `urllib3`.

## Important Commands

- `python -m pip install ./packages/legacy-sdk` installs the original SDK and
  its `urllib3<2` requirement.
- `python -m pip install --no-deps ./packages/modern-sdk` deliberately
  bypasses dependency resolution so the broken state can be inspected.
- `python -m pip check` reports unmet installed requirements.
- `python -m pip install --force-reinstall ./packages/legacy-sdk-compatible ./packages/modern-sdk`
  installs the compatible SDK release and modern SDK.
- `python -m dependency_conflict.report` prints installed versions.

## Sample Input

There is no program input. The local package metadata supplies the conflicting
requirements:

```text
legacy-sdk 1.0.0: urllib3<2
modern-sdk 1.0.0: urllib3>=2
```

## Expected Output

The first `pip check` reports that the installed `modern-sdk` requirement is
unsatisfied. In the verified run, it printed:

```text
modern-sdk 1.0.0 has requirement urllib3>=2, but you have urllib3 1.26.20.
```

`legacy-sdk` is satisfied by 1.26.20; the conflict exists because no urllib3
version can satisfy both SDK metadata requirements at the same time.

After installing the compatibility release:

```text
No broken requirements found.
```

## Step-by-Step Approach

1. Create and activate a dedicated `.venv-conflict` environment.
2. Install `./packages/legacy-sdk`. Pip installs `urllib3<2`.
3. Install `./packages/modern-sdk` with `--no-deps`. This intentionally
   bypasses pip's resolver so both incompatible SDKs can coexist long enough
   to demonstrate the problem.
4. Run `python -m pip check` and observe that `modern-sdk` is unmet while the
   installed urllib3 version still satisfies `legacy-sdk`.
5. Run `python -m dependency_conflict.report` to see the installed versions.
6. Replace the legacy release with `legacy-sdk-compatible` version `1.0.1`.
   This compatibility update changes the requirement to `urllib3>=2,<3`.
7. Reinstall both compatible SDK distributions and run `python -m pip check`
   again. It must report no broken requirements.

## Important Edge Cases

- Installing both original SDKs normally fails resolution. `--no-deps` is used
  only to reproduce an already-broken installed state for `pip check`.
- A constraints file cannot make `<2` and `>=2` compatible. The correct fix is
  to update an SDK that has been verified to support the newer API or choose
  different SDK releases.
- `pip check` validates installed package metadata; it does not prove that the
  SDK code itself is behaviorally compatible.
- Keep the conflict demonstration in its own virtual environment.

## How to Run the Demonstration

Windows PowerShell, from this problem folder:

```powershell
python -m venv .venv-conflict
.\.venv-conflict\Scripts\Activate.ps1
python -m pip install .
python -m pip install .\packages\legacy-sdk
python -m pip install --no-deps .\packages\modern-sdk
python -m pip check
python -m dependency_conflict.report

python -m pip install --force-reinstall .\packages\legacy-sdk-compatible .\packages\modern-sdk
python -m pip check
python -m dependency_conflict.report
deactivate
```

Linux/macOS, from this problem folder:

```bash
python3 -m venv .venv-conflict
source .venv-conflict/bin/activate
python -m pip install .
python -m pip install ./packages/legacy-sdk
python -m pip install --no-deps ./packages/modern-sdk
python -m pip check
python -m dependency_conflict.report

python -m pip install --force-reinstall ./packages/legacy-sdk-compatible ./packages/modern-sdk
python -m pip check
python -m dependency_conflict.report
deactivate
```

Use the isolated environment only; do not install either SDK in the shared
repository environment.
