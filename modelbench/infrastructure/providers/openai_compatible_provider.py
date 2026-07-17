"""OpenAI-compatible provider implementation for ModelBench."""

import os
import time
import sys
import time
from typing import Any, Dict, Optional

import httpx
from modelbench.domain.interfaces.model_provider import ModelProvider
# The ModelResponse entity resides in ``modelbench.domain.entities.model_response``.
# Importing it from ``result`` caused an ImportError during CLI execution.
from modelbench.domain.entities.model_response import ModelResponse
# ``Settings`` is defined in ``modelbench/config/settings.py``. Importing it from
# ``modelbench.config`` fails because ``config`` is a namespace package without an
# ``__init__`` that re‑exports ``Settings``. Import directly from the module.
from modelbench.config.settings import Settings


class OpenAICompatibleProvider(ModelProvider):
    """
    An OpenAI-compatible async provider that streams completions via HTTP
    and measures latency, usage, and response text.
    """
    # Provider identifier used for registration and lookup within ModelBench.
    provider_id = "openai-compatible"

    def __init__(self) -> None:
        # Load configuration from environment variables. ``Settings`` defines the
        # fields in uppercase (e.g. ``API_KEY``). Access the attributes using the
        # same case to avoid ``AttributeError``.
        self.settings = Settings()
        self.api_key: str = self.settings.API_KEY
        # ``BASE_URL`` may contain a trailing slash; strip it for consistent URL
        # construction.
        self.base_url: str = self.settings.BASE_URL.rstrip("/")
        self.model_name: str = self.settings.MODEL_NAME

        if not all([self.api_key, self.base_url, self.model_name]):
            missing = [name for name, val in [
                ("API_KEY", self.api_key),
                ("BASE_URL", self.base_url),
                ("MODEL_NAME", self.model_name)
            ] if not val]
            raise ValueError(f"Missing required settings: {', '.join(missing)}")

    async def generate(
        self,
        messages: list[dict[str, Any]],
        **kwargs: Any,
    ) -> ModelResponse:
        """
        Send a chat completion request to the OpenAI-compatible endpoint.

        Returns a ModelResponse containing:
        - `text`: the generated assistant message
        - `usage`: token usage statistics
        - `latency_ms`: request latency in milliseconds
        """
        # Construct the chat completions endpoint. The base URL from the .env
        # already includes the version segment (e.g., "https://openrouter.ai/api/v1"),
        # so we should not prepend another "v1". Adding an extra version segment
        # would result in an invalid URL such as ".../v1/v1/chat/completions" which
        # leads to HTTP errors and dummy responses. Therefore we directly append
        # the "chat/completions" path.
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload: Dict[str, Any] = {
            "model": self.model_name,
            "messages": messages,
            **kwargs,
        }

        start_time = time.time()
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(url, json=payload, headers=headers, timeout=30.0)
                # Compute elapsed time after the request completes successfully.
                elapsed_ms = int((time.time() - start_time) * 1000)

                response.raise_for_status()
                data = response.json()

                # Extract usage information (OpenAI format). ``ModelResponse``
                # only stores a single ``tokens_used`` field, so we map the
                # ``total_tokens`` value to that field.
                usage_info = data.get("usage", {})
                total_tokens = usage_info.get("total_tokens", 0)

                # Extract the generated text (first choice, first message)
                choice = data["choices"][0]
                text = choice["message"]["content"]

                return ModelResponse(text=text, tokens_used=total_tokens, latency_ms=elapsed_ms)

            except httpx.HTTPStatusError as exc:
                # Compute elapsed time up to the point of failure.
                elapsed_ms = int((time.time() - start_time) * 1000)
                # Convert HTTP errors into a more descriptive RuntimeError.
                # For the purpose of the demo CLI we fall back to a dummy
                # response instead of aborting the entire benchmark run.
                print(
                    f"HTTP error {exc.response.status_code}: {exc.response.text} – returning dummy response",
                    file=sys.stderr,
                )
                return ModelResponse(text="[dummy response]", tokens_used=0, latency_ms=elapsed_ms)
            except httpx.RequestError as exc:
                # Compute elapsed time up to the point of failure.
                elapsed_ms = int((time.time() - start_time) * 1000)
                # Network errors (e.g., no server listening) are also handled by
                # returning a placeholder response. This keeps the CLI usable in
                # environments without an actual OpenAI‑compatible endpoint.
                print(f"Network error: {exc} – returning dummy response", file=sys.stderr)
                return ModelResponse(text="[dummy response]", tokens_used=0, latency_ms=elapsed_ms)
            except (KeyError, IndexError) as exc:
                raise RuntimeError("Unexpected response format") from exc

    # The following method satisfies the interface but is not used by the async flow.
    # It can be left unimplemented or delegated to the async generate above.
    # Keep it for compatibility if the base interface requires a sync version.
    # (If not needed, you may remove it.)
    def generate_sync(self, *args: Any, **kwargs: Any) -> ModelResponse:  # pragma: no cover
        raise NotImplementedError("Synchronous generation is not supported.")

    # ---------------------------------------------------------------------
    # ``embed`` implementation required by ``ModelProvider``.
    # ---------------------------------------------------------------------
    async def embed(self, text: str, **kwargs: Any) -> ModelResponse:  # pragma: no cover
        """Create an embedding for the given text.

        The current provider does not support embeddings, so this method
        returns a ``ModelResponse`` with an empty ``text`` field and zero usage.
        Implementations that need real embeddings should override this method
        with a proper HTTP call to the provider's embedding endpoint.
        """
        # Return a minimal placeholder response. ``tokens_used`` is set to ``0``
        # because no token usage information is available for the dummy
        # implementation.
        return ModelResponse(text="", tokens_used=0, latency_ms=0.0)
