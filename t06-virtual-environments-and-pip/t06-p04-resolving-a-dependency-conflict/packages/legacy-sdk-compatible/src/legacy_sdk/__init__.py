"""A compatibility update for the local legacy SDK.

This release changes the declared urllib3 requirement to the 2.x line.
"""

__version__ = "1.0.1"


def describe() -> str:
    """Return a short identification string for the compatible SDK."""
    return f"legacy-sdk {__version__}"
