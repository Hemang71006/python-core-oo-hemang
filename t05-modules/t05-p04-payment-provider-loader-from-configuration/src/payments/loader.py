"""Load a single payment provider implementation on demand."""

from importlib import import_module
from typing import Protocol, runtime_checkable

_AVAILABLE_PROVIDERS = ("razorpay", "stripe")


class ProviderNotFoundError(LookupError):
    """Raised when a requested payment provider is not supported."""


@runtime_checkable
class PaymentProvider(Protocol):
    """Describe the public interface required from a provider module."""

    def charge(self, amount: float) -> str:
        """Return a confirmation for charging the supplied amount."""
        ...


def get_provider(name: str) -> PaymentProvider:
    """Dynamically import and return the requested provider."""
    if not isinstance(name, str):
        raise TypeError("provider name must be a string.")

    provider_name = name.strip().lower()
    if provider_name not in _AVAILABLE_PROVIDERS:
        available = ", ".join(_AVAILABLE_PROVIDERS)
        raise ProviderNotFoundError(f"{name!r} not found. Available: {available}")

    provider = import_module(
        f".providers.{provider_name}",
        package=__package__,
    )
    if not isinstance(provider, PaymentProvider):
        raise TypeError(f"Provider module {provider_name!r} has no charge method.")
    return provider
