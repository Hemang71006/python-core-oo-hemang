"""
Problem: Insurance Premium Engine with Template Method
Author: Hemang
Date: 04-12-2026
"""

import math
from abc import ABC, abstractmethod


class Policy(ABC):
    """Define the fixed premium workflow shared by every product."""

    def premium(self) -> float:
        """Run the fixed workflow: base premium, risk loading and discounts."""
        base = self.base_premium()
        loading = self.risk_loading()
        discount = self.discounts()
        return base + loading - discount

    @abstractmethod
    def base_premium(self) -> float:
        """Return the base premium for the product."""
        raise NotImplementedError

    @abstractmethod
    def risk_loading(self) -> float:
        """Return the risk loading added to the base premium."""
        raise NotImplementedError

    @abstractmethod
    def discounts(self) -> float:
        """Return the discount removed from the base premium."""
        raise NotImplementedError


class HealthPolicy(Policy):
    """Premium rules for a health policy."""

    BASE_PCT: int = 1
    AGE_THRESHOLD: int = 40
    AGE_LOAD_PCT: int = 20
    SMOKER_LOAD_PCT: int = 30

    def __init__(self, age: int, sum_insured: int | float, smoker: bool) -> None:
        if isinstance(age, bool) or not isinstance(age, int):
            raise TypeError("age must be an integer.")
        if age <= 0:
            raise ValueError("age must be positive.")
        if isinstance(sum_insured, bool) or not isinstance(sum_insured, (int, float)):
            raise TypeError("sum_insured must be a number.")
        if not math.isfinite(sum_insured) or sum_insured <= 0:
            raise ValueError("sum_insured must be finite and positive.")
        if not isinstance(smoker, bool):
            raise TypeError("smoker must be a boolean.")

        self._age = age
        self._sum_insured = sum_insured
        self._smoker = smoker

    def base_premium(self) -> float:
        # Base premium is one percent of the sum insured.
        return self._sum_insured * self.BASE_PCT / 100

    def risk_loading(self) -> float:
        base = self.base_premium()
        loading = 0.0
        # Policyholders aged 40 and above load twenty percent of the base.
        if self._age >= self.AGE_THRESHOLD:
            loading += base * self.AGE_LOAD_PCT / 100
        # Smokers load thirty percent of the base.
        if self._smoker:
            loading += base * self.SMOKER_LOAD_PCT / 100
        return loading

    def discounts(self) -> float:
        # Health policies apply no additional discount.
        return 0.0


class MotorPolicy(Policy):
    """Premium rules for a motor policy."""

    BASE_PCT: int = 3

    def __init__(self, idv: int | float, ncb_pct: int | float) -> None:
        if isinstance(idv, bool) or not isinstance(idv, (int, float)):
            raise TypeError("idv must be a number.")
        if not math.isfinite(idv) or idv <= 0:
            raise ValueError("idv must be finite and positive.")
        if isinstance(ncb_pct, bool) or not isinstance(ncb_pct, (int, float)):
            raise TypeError("ncb_pct must be a number.")
        if not math.isfinite(ncb_pct) or not 0 <= ncb_pct <= 100:
            raise ValueError("ncb_pct must be between 0 and 100.")

        self._idv = idv
        self._ncb_pct = ncb_pct

    def base_premium(self) -> float:
        # Base premium is three percent of the vehicle's IDV.
        return self._idv * self.BASE_PCT / 100

    def risk_loading(self) -> float:
        # Motor policies add no risk loading in this model.
        return 0.0

    def discounts(self) -> float:
        # The no-claim bonus reduces the base premium by the given percentage.
        return self.base_premium() * self._ncb_pct / 100


def main() -> None:
    """Run the insurance premium example."""
    print(HealthPolicy(age=45, sum_insured=500000, smoker=True).premium())
    print(MotorPolicy(idv=600000, ncb_pct=20).premium())


if __name__ == "__main__":
    main()
