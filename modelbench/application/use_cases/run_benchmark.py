"""Run benchmark use case.

This use case defines the structure for executing benchmarking tasks. It intentionally omits actual benchmarking logic and external API calls,
focusing solely on the structural framework and comprehensive documentation.
The implementation provides a clear template for extending benchmark
functionality while maintaining a clean separation of concerns.
"""

from ...domain.entities.result import Result
from ...domain.interfaces.model_provider import ModelProvider
from ...domain.value_objects.benchmark_config import BenchmarkConfig
from typing import List
import uuid
from datetime import datetime

from modelbench.infrastructure.storage.json_repository import JsonRepository

class RunBenchmarkUseCase:
    """
    Use case for orchestrating benchmark execution.

    This class provides the structural framework for running benchmarks.
    It does not contain concrete benchmarking logic or API integration.
    Instead, it defines the interface and documentation for implementing
    benchmark workflows.
    """

    def __init__(
        self,
        model_provider: ModelProvider,
        config: BenchmarkConfig,
    ) -> None:
        """
        Initialize the benchmark use case.

        Args:
            model_provider: Provider for obtaining model instances.
            config: Configuration containing benchmark settings.
        """
        self._model_provider = model_provider
        self._config = config

    def execute(self) -> List[Result]:
        """
        Execute the benchmark workflow.

        Returns:
            List of Result entities representing benchmark outcomes.
        """
        import asyncio

        # Sample prompts for benchmarking
        prompts = [
            "Explain the difference between supervised and unsupervised learning.",
            "What are the main components of a neural network?",
        async def run_prompt(prompt: str) -> Result:
            # Prepare messages for the provider
            messages = [{"role": "user", "content": prompt}]
            # Use the injected model provider to generate a response
            response = await self._model_provider.generate(messages)
            # Prepare result fields
            result_id = str(uuid.uuid4())
            version = getattr(self._config, "benchmark_version", "v1")
            model_name = getattr(self._config, "model_name", "unknown")
            # Retrieve the provider identifier from the model provider instance, if available.
            # This identifier is stored in the Result entity's `provider_id` field.
            # If the attribute does not exist, default to an empty string to avoid hardcoding.
            provider_name = getattr(self._model_provider, "provider_id", "unknown")
            provider_id = getattr(self._model_provider, "provider_id", "")
            # Extract latency, response text, and token usage from the ModelResponse
            latency_ms = response.latency_ms if response.latency_ms is not None else 0.0
            response_text = response.text
            tokens_used = response.tokens_used if response.tokens_used is not None else 0
            timestamp = datetime.utcnow().isoformat()
            # Debug logging for provider class and ID
            print("DEBUG_PROVIDER_CLASS:", type(self._model_provider).__name__)
            print("DEBUG_PROVIDER_ID:", repr(getattr(self._model_provider, "provider_id", None)))
            # Create Result entity with additional fields from ModelResponse
            result = Result(
                run_id=result_id,
                benchmark_version=version,
                model_name=model_name,
                provider=provider_name,
                latency_ms=latency_ms,
                timestamp=timestamp,
                response_text=response_text,
                tokens_used=tokens_used,
                provider_id=provider_id,
            )
            # Persist result
            repository.save_run_result(run_id=result_id, result=result.dict())
            return result
                provider_id=provider_id,
            )
            # Persist result
            repository.save_run_result(run_id=result_id, result=result.dict())
            return result

        # Execute prompts sequentially (or concurrently)
        async def execute_all():
            tasks = [run_prompt(p) for p in prompts]
            nonlocal results
            results = await asyncio.gather(*tasks)
            # Generate summary after all results are collected
            summary = {
                "total_runs": len(results),
                "run_ids": [r.run_id for r in results],
                "prompt_count": len(prompts),
            }
            repository.save_run_summary(run_id="summary", summary=summary)
            return results

        # Run the async workflow
        return asyncio.run(execute_all())