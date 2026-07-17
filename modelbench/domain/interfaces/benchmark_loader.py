"""Benchmark loader interface."""

from __future__ import annotations

import abc
from typing import List, Protocol, runtime_checkable

# Simple Prompt data structure
@runtime_checkable
class Prompt(Protocol):
    """Minimal Prompt structure for benchmark data."""
    id: str
    instruction: str
    input: str
    output: str

class BenchmarkLoader(Protocol):
    """Interface for loading benchmark datasets."""
    async def load(self, file_path: str) -> List[Prompt]:
        """Load prompts from a JSONL file."""
        ...


# Later implementation will be provided in jsonl_loader.py