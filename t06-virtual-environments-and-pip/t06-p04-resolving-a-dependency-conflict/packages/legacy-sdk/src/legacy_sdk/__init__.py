"""A local legacy SDK for the dependency conflict demonstration.

Its package metadata requires urllib3 below version 2.
"""

__version__ = "1.0.0"


def describe() -> str:
    """Return a short identification string for the legacy SDK."""
    return f"legacy-sdk {__version__}"
