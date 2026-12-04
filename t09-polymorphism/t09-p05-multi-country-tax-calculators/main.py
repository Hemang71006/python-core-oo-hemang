"""
Problem: Multi-Country Tax Calculators
Author: Hemang
Date: 04-12-2026
"""

import importlib.util
import sys
from abc import ABC, abstractmethod
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any, Callable, Protocol


def _load_topic7_money_class() -> Any:
    """Load the Money class from Topic 7 P05 without modifying that topic."""
    module_path = (
        Path(__file__).resolve().parents[2]
        / "t07-oo-python-class-and-object"
        / "t07-p05-money-value-object"
        / "main.py"
    )
    spec = importlib.util.spec_from_file_location("t07_p05_money", module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load Money from {module_path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return getattr(module, "Money")


Money = _load_topic7_money_class()


class MoneyLike(Protocol):
    """Describe the parts of the Topic 7 Money object used by a policy."""

    @property
    def amount(self) -> Decimal:
        """Return the exact decimal amount."""
        ...

    @property
    def currency(self) -> str:
        """Return the currency code."""
        ...


class UnknownRegionError(ValueError):
    """Raise when no tax policy is registered for a region."""


class TaxPolicy(ABC):
    """Define the common interface for every regional tax policy."""

    currency: str
    rate: Decimal

    @abstractmethod
    def tax(self, amount: MoneyLike) -> MoneyLike:
        """Return the tax owed on the amount as a new Money object."""
        raise NotImplementedError


_POLICIES: dict[str, type[TaxPolicy]] = {}


def register(region: str) -> Callable[[type[TaxPolicy]], type[TaxPolicy]]:
    """Return a decorator that registers a policy class for a region."""
    if not isinstance(region, str) or not region.strip():
        raise ValueError("region must be a non-empty string.")

    key = region.strip().upper()

    def decorator(policy_class: type[TaxPolicy]) -> type[TaxPolicy]:
        # The decorator adds the class to the registry without changing it.
        _POLICIES[key] = policy_class
        return policy_class

    return decorator


class PercentageTaxPolicy(TaxPolicy):
    """Apply one percentage rate and round the result to two decimals."""

    def tax(self, amount: MoneyLike) -> MoneyLike:
        """Calculate the tax and keep the currency of the input amount."""
        tax_amount = (amount.amount * self.rate).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        return Money(tax_amount, amount.currency)


@register("IN")
class IndiaGstPolicy(PercentageTaxPolicy):
    """Charge India's 18 percent GST."""

    currency = "INR"
    rate = Decimal("0.18")


@register("AE")
class UaeVatPolicy(PercentageTaxPolicy):
    """Charge the UAE's 5 percent VAT."""

    currency = "AED"
    rate = Decimal("0.05")


@register("US-CA")
class CaliforniaSalesTaxPolicy(PercentageTaxPolicy):
    """Charge California's 7.25 percent sales tax."""

    currency = "USD"
    rate = Decimal("0.0725")


def tax_for(region: str, amount: MoneyLike) -> MoneyLike:
    """Return the tax for a region by delegating to its registered policy."""
    if not isinstance(region, str):
        raise TypeError("region must be a string.")
    if not isinstance(amount, Money):
        raise TypeError("amount must be a Money object.")
    if amount.amount < 0:
        raise ValueError("amount cannot be negative.")

    normalized = region.strip().upper()
    policy_class = _POLICIES.get(normalized)

    if policy_class is None:
        supported = ", ".join(_POLICIES)
        raise UnknownRegionError(
            f"'{normalized}' is not a supported tax region. Use: {supported}"
        )

    policy = policy_class()
    if amount.currency != policy.currency:
        raise ValueError(
            f"{normalized} tax expects {policy.currency}, got {amount.currency}"
        )

    return policy.tax(amount)


def main() -> None:
    """Run the multi-country tax calculator example."""
    print(tax_for("IN", Money(Decimal("1000"), "INR")))
    print(tax_for("AE", Money(Decimal("1000"), "AED")))
    print(tax_for("US-CA", Money(Decimal("1000"), "USD")))


if __name__ == "__main__":
    main()
