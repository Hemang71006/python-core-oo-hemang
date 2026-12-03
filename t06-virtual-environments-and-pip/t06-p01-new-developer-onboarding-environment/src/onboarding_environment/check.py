"""Report interpreter details so developers can verify virtual environment use.

Run this module after activating an environment and installing requests.
"""

from __future__ import annotations

import importlib.util
import sys


def in_virtual_env() -> bool:
    """Return True when the interpreter runs inside a virtual environment."""
    # A virtual environment changes prefix but keeps the base interpreter path.
    return sys.prefix != sys.base_prefix


def has_requests() -> bool:
    """Return True when requests is installed for this interpreter."""
    return importlib.util.find_spec("requests") is not None


def report() -> str:
    """Return a short report about the active interpreter."""
    env = "yes" if in_virtual_env() else "no"
    requests = "yes" if has_requests() else "no"
    return (
        f"executable: {sys.executable}\n"
        f"version: {sys.version.split()[0]}\n"
        f"virtual environment: {env}\n"
        f"requests installed: {requests}"
    )


def main() -> None:
    """Print the active interpreter report."""
    print(report())


if __name__ == "__main__":
    main()
