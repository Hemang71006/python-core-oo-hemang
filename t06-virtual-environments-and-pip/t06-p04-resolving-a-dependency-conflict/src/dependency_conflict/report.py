"""Report the versions of the local SDK distributions and urllib3.

Run this module before and after applying the compatibility update.
"""

from __future__ import annotations

from importlib.metadata import version

DISTRIBUTIONS = ("legacy-sdk", "modern-sdk", "urllib3")


def installed_versions() -> dict[str, str]:
    """Return installed versions for both SDKs and their shared dependency."""
    return {distribution: version(distribution) for distribution in DISTRIBUTIONS}


def format_report() -> str:
    """Format the installed SDK and urllib3 versions."""
    return "\n".join(
        f"{distribution}: {installed_version}"
        for distribution, installed_version in installed_versions().items()
    )


def main() -> None:
    """Print the installed package versions."""
    print(format_report())


if __name__ == "__main__":
    main()
