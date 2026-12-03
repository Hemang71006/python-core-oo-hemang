"""Expose the alternative type-only import solution."""

from .accounts import Account
from .transactions import Transaction

__all__ = ["Account", "Transaction"]
