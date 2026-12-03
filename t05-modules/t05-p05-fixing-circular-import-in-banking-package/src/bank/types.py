"""Shared banking types used to keep package dependencies one-directional."""

from typing import NewType, TypedDict

AccountId = NewType("AccountId", str)


class TransactionRecord(TypedDict):
    """Data needed to apply a transaction to an account."""

    account_id: AccountId
    amount: float
