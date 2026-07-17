"""PromptExecutor for asynchronous prompt execution."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any
from modelbench.config import Settings
from modelbench.domain.result import BenchmarkResult
from modelbench.factories.provider_factory import ProviderFactory
from modelbench.domain.interfaces.model_provider import ModelProvider
from modelbench.domain.entities.model_response import ModelResponse

class PromptExecutor:
    def __init__(self, provider_factory: ProviderFactory, settings: Settings | None = None):
        """
        Initialize PromptExecutor with provider factory and settings.
        
        Args:
            provider_factory: Factory for creating provider instances
            settings: Configuration settings (defaults to Settings())
        """
        self.provider_factory = provider_factory
        self.settings = settings or Settings()

    async def execute(self, prompt: str) -> BenchmarkResult:
        """
        Execute a prompt asynchronously and return a result entity.
        
        Args:
            prompt: Input prompt to execute
            
        Returns:
            BenchmarkResult: Result entity containing execution details
        """
        # Convert prompt to messages format expected by providers
        messages = [{"role": "user", "content": prompt}]
        
        # Get provider instance (using openai-compatible as default)
        provider: ModelProvider = self.provider_factory.create("openai-compatible")
        
        # Execute generation and measure latency (handled internally by provider)
        response: ModelResponse = await provider.generate(messages)
        
        # Create and return result entity
        return BenchmarkResult(
            run_id=str(uuid.uuid4()),
            benchmark_version=self.settings.benchmark_version,
            provider_id=provider.provider_id,
            prompt=prompt,
            response=response.text,
            timestamp=datetime.utcnow()
        )