"""Compare normalized pip freeze output from two Python interpreters.

Usage:
    python src/reproducible_build/compare_envs.py <python-a> <python-b>

Exit status is 0 when the dependency lists match, 1 otherwise.
"""

from __future__ import annotations

import re
import subprocess
import sys


def normalize_pin(line: str) -> str:
    """Normalize a package pin's name and surrounding whitespace."""
    parts = line.strip().split("==", maxsplit=1)
    if len(parts) != 2:
        return line.strip().lower()
    name = re.sub(r"[-_.]+", "-", parts[0]).lower()
    return f"{name}=={parts[1].strip().lower()}"


def freeze(interpreter: str) -> list[str]:
    """Return sorted, normalized package pins from an interpreter's pip."""
    result = subprocess.run(
        [interpreter, "-m", "pip", "freeze"],
        check=True,
        capture_output=True,
        text=True,
    )
    return sorted(
        normalize_pin(line) for line in result.stdout.splitlines() if line.strip()
    )


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: compare_envs.py <python-a> <python-b>", file=sys.stderr)
        return 2
    first, second = argv[1], argv[2]
    list_a = freeze(first)
    list_b = freeze(second)
    only_a = sorted(set(list_a) - set(list_b))
    only_b = sorted(set(list_b) - set(list_a))
    if not only_a and not only_b:
        print(f"Match: both environments have the same {len(list_a)} pins.")
        return 0
    print("Mismatch between environments.")
    for pin in only_a:
        print(f"  only in first:  {pin}")
    for pin in only_b:
        print(f"  only in second: {pin}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
