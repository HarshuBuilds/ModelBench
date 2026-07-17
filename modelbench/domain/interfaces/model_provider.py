"""Interfaces for model providers."""

from abc import ABC, abstractmethod
# ``ModelResponse`` lives in ``modelbench.domain.entities.model_response``.
# Importing it from ``result`` caused an ImportError because ``result`` defines
# a different entity (``Result``). The correct import is fixed below.
from ..entities.model_response import ModelResponse
from typing import Any, Dict, List


class ModelProvider(ABC):
    """Abstract base class for model providers.

    This interface defines the contract for interacting with model backends.
    Implementations should be async-ready and return a :class:`ModelResponse`
    for each operation.
    """

    @abstractmethod
    async def generate(self, messages: List[Dict[str, Any]], **kwargs: Any) -> ModelResponse:
        """Generate a response for the given list of messages.

        Args:
            messages: A list of message dictionaries following the OpenAI chat
                format, e.g. ``[{"role": "user", "content": "..."}]``.
            **kwargs: Additional arguments passed to the model.

        Returns:
            A :class:`ModelResponse` object containing the generated output.
        """
        ...

    @abstractmethod
    async def embed(self, text: str, **kwargs: Any) -> ModelResponse:
        """Create an embedding for the given text.

        Args:
            text: The input text to embed.
            **kwargs: Additional arguments passed to the model.

        Returns:
            A :class:`ModelResponse` object containing the embedding.
        """
        ...

    def get_parameters(self) -> Dict[str, Any]:
        """Return a dictionary of provider-specific parameters.

        Returns:
            A dictionary mapping parameter names to their values.
        """
        return {}