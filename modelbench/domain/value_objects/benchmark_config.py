"""Value objects for benchmark configuration."""

from typing import Optional
from pydantic import BaseModel, Field


class BenchmarkConfig(BaseModel):
    """Configuration value object for benchmark execution.
    
    Attributes:
        benchmark_version: Version identifier for the benchmark.
        model_name: Name of the model to benchmark.
        num_runs: Number of times to run each prompt.
        timeout_seconds: Maximum time allowed per request.
    """
    
    benchmark_version: str = Field("v1", description="Version identifier for the benchmark")
    model_name: str = Field(..., description="Name of the model to benchmark")
    num_runs: int = Field(1, description="Number of times to run each prompt")
    timeout_seconds: Optional[int] = Field(None, description="Maximum time allowed per request")
