"""Factory for creating provider instances.

The factory maps a provider name to a concrete class. In a full implementation
the factory would also inject configuration values.
"""

from __future__ import annotations

from typing import Dict, Type

from modelbench.domain.interfaces.model_provider import ModelProvider
from modelbench.infrastructure.providers.openai_compatible_provider import OpenAICompatibleProvider


class ProviderFactory:
    """Factory that returns provider instances based on configuration."""

    _providers: Dict[str, Type[ModelProvider]] = {
        "openai-compatible": OpenAICompatibleProvider,
        # Additional providers can be added here.
    }

    @classmethod
    async def get_provider(cls, name: str) -> ModelProvider:
        """Return an instance of the requested provider.

        Parameters
        ----------
        name:
            Name of the provider (e.g., ``"openai"``).

        Returns
        -------
        ModelProvider:
            An instance of the requested provider.

        Raises
        ------
        ValueError:
            If the provider name is not registered.
        """
        provider_cls = cls._providers.get(name.lower())
        if provider_cls is None:
            raise ValueError(f"Provider '{name}' is not registered.")
        # In a real implementation, you might pass configuration to the provider.
        return provider_cls()
