"""A local modern SDK for the dependency conflict demonstration.

Its package metadata requires urllib3 version 2 or later.
"""

__version__ = "1.0.0"


def describe() -> str:
    """Return a short identification string for the modern SDK."""
    return f"modern-sdk {__version__}"
