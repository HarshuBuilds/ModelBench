"""Result model for benchmark execution.

This model captures the outcome of a benchmark run, including metadata such as
the run identifier and the benchmark version. It is a Pydantic v2 model.
"""

from __future__ import annotations

from datetime import datetime
from uuid import UUID, uuid4
from typing import Optional

from pydantic import BaseModel, Field


class BenchmarkResult(BaseModel):
    """Pydantic model representing a benchmark result.

    Attributes
    ----------
    run_id:
        Unique identifier for the benchmark run.
    benchmark_version:
        Version string of the benchmark definition.
    provider_id:
        Identifier of the provider that executed the prompt.
    prompt:
        The prompt that was sent to the provider.
    response:
        The raw response returned by the provider.
    timestamp:
        Timestamp when the result was recorded.
    """

    run_id: UUID = Field(default_factory=uuid4, description="Unique run identifier")
    benchmark_version: str = Field(..., description="Version of the benchmark")
    provider_id: str = Field(..., description="Provider identifier")
    prompt: str = Field(..., description="Prompt sent to the provider")
    response: str = Field(..., description="Raw response from the provider")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Result timestamp")
