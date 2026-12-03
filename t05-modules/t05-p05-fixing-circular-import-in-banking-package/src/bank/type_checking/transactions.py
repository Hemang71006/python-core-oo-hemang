"""Transaction example using a type-only account import."""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .accounts import Account


@dataclass(frozen=True)
class Transaction:
    """Represent a transaction linked to an account instance."""

    account: Account
    amount: float

    def __post_init__(self) -> None:
        """Reject transaction amounts that cannot be applied."""
        if not math.isfinite(self.amount) or self.amount <= 0:
            raise ValueError("transaction amount must be finite and positive.")
