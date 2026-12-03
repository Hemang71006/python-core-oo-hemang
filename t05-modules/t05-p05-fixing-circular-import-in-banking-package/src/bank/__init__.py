"""Expose the shared-type solution for bank accounts and transactions."""

from .accounts import Account
from .transactions import create_transaction
from .types import AccountId, TransactionRecord

__all__ = ["Account", "AccountId", "TransactionRecord", "create_transaction"]
