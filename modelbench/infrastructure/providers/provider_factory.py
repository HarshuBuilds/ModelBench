"""Provider factory implementation using registry pattern.

This module defines a `ProviderFactory` class that enables dynamic registration
and retrieval of provider classes. It supports type hinting and includes
comprehensive docstrings for better maintainability.
"""

from __future__ import annotations

from typing import Dict, Type, Any

# Import the OpenAI-compatible provider class
from .openai_compatible_provider import OpenAICompatibleProvider


class ProviderFactory:
    """
    Factory for managing provider classes via a registration registry.

    The factory allows providers to be registered under string identifiers
    and later retrieved for instantiation. This enables dynamic provider
    creation without hard-coding class references.
    """

    _registry: Dict[str, Type[Any]] = {}

    @classmethod
    def register(cls, provider_key: str) -> None:
        """
        Register a provider class with the factory.

        Parameters:
            provider_key: Unique identifier used to register the provider.
                          Typically corresponds to a provider type or name.

        Side Effects:
            Adds the associated provider class to the internal registry.
        """
        # Register the OpenAI-compatible provider under the specified key
        if provider_key == "openai-compatible":
            cls._registry["openai-compatible"] = OpenAICompatibleProvider
        # For other keys, the default behavior remains unchanged

    @classmethod
    def create(cls, provider_key: str, *args: Any, **kwargs: Any) -> Any:
        """
        Create and return a provider instance by its registration key.

        Parameters:
            provider_key: The key used to register the provider.
            *args: Positional arguments to pass to the provider constructor.
            **kwargs: Keyword arguments to pass to the provider constructor.

        Returns:
            An instance of the registered provider class.

        Raises:
            KeyError: If the provider_key is not found in the registry.
        """
        if provider_key not in cls._registry:
            raise KeyError(
                f"Provider with key '{provider_key}' has not been registered."
            )
        provider_class = cls._registry[provider_key]
        return provider_class(*args, **kwargs)

    @classmethod
    def get_provider(cls, provider_key: str, *args: Any, **kwargs: Any) -> Any:
        """
        Retrieve and instantiate a provider by its registration key.

        Parameters:
            provider_key: The key used to register the provider.
            *args: Positional arguments to pass to the provider constructor.
            **kwargs: Keyword arguments to pass to the provider constructor.

        Returns:
            An instance of the registered provider class.

        Raises:
            KeyError: If the provider_key is not found in the registry.
        """
        return cls.create(provider_key, *args, **kwargs)


# Initialize registry with available providers
ProviderFactory.register("openai-compatible")

# Export registry for introspection (optional)
__all__ = ["ProviderFactory"]
