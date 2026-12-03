"""Report which runtime and optional development dependencies are installed.

Run this module after installing the project normally or with its dev extra.
"""

from __future__ import annotations

from importlib.util import find_spec

DEV_TOOLS = ("pytest", "ruff", "mypy")


def is_installed(module_name: str) -> bool:
    """Return whether a top-level module can be imported in this environment."""
    return find_spec(module_name) is not None


def format_report() -> str:
    """Format the runtime and development dependency installation status."""
    requests_status = "installed" if is_installed("requests") else "not installed"
    lines = [f"requests: {requests_status}", "development tools:"]
    lines.extend(
        f"{tool}: {'installed' if is_installed(tool) else 'not installed'}"
        for tool in DEV_TOOLS
    )
    return "\n".join(lines)


def main() -> None:
    """Print the current dependency installation status."""
    print(format_report())


if __name__ == "__main__":
    main()
