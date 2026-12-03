"""Compare installed package versions with the generated hash lock.

Run this module after installing requirements.lock with --require-hashes.
"""

from __future__ import annotations

import re
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

PIN_PATTERN = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)==([^\s;\\]+)")


def locked_versions(lock_file: Path) -> dict[str, str]:
    """Read normalized exact package versions from a pip-compile lock file."""
    pins: dict[str, str] = {}
    for raw_line in lock_file.read_text(encoding="utf-8").splitlines():
        match = PIN_PATTERN.match(raw_line.strip())
        if match is not None:
            name = re.sub(r"[-_.]+", "-", match.group(1)).lower()
            pins[name] = match.group(2)
    if not pins:
        raise ValueError(f"No exact package pins found in {lock_file}.")
    return pins


def find_mismatches(lock_file: Path) -> list[str]:
    """Return missing or differently versioned distributions from the lock."""
    mismatches: list[str] = []
    for name, expected in locked_versions(lock_file).items():
        try:
            installed = version(name)
        except PackageNotFoundError:
            mismatches.append(f"{name}: missing (expected {expected})")
            continue
        if installed != expected:
            mismatches.append(f"{name}: installed {installed}, expected {expected}")
    return mismatches


def main() -> None:
    """Print whether installed packages match requirements.lock."""
    lock_file = Path("requirements.lock")
    mismatches = find_mismatches(lock_file)
    if mismatches:
        print("Installed packages do not match the lock:")
        for mismatch in mismatches:
            print(f"- {mismatch}")
        raise SystemExit(1)
    package_count = len(locked_versions(lock_file))
    print(f"All {package_count} locked packages are installed at expected versions.")


if __name__ == "__main__":
    main()
