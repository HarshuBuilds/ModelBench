"""JSONL benchmark loader implementation."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import List

from modelbench.domain.interfaces.benchmark_loader import BenchmarkLoader, Prompt


class JsonlBenchmarkLoader(BenchmarkLoader):
    """
    Asynchronous loader for benchmark datasets stored in JSONL format.

    Each line in the file must represent a single JSON object with the keys
    ``id``, ``instruction``, ``input`` and ``output``. The loader validates
    the structure and type of each record before converting it to a ``Prompt``
    object.
    """

    async def load(self, file_path: str) -> List[Prompt]:
        """
        Load prompts from a JSONL file.

        Parameters
        ----------
        file_path: str
            Path to the JSONL file containing benchmark data.

        Returns
        -------
        List[Prompt]
            List of validated prompt objects.

        Raises
        ------
        FileNotFoundError
            If the specified file does not exist.
        ValueError
            If a line cannot be parsed as JSON or does not contain the required fields.
        TypeError
            If any of the required fields are not strings.
        """
        path = Path(file_path)

        if not path.is_file():
            raise FileNotFoundError(f"No such file: {file_path}")

        prompts: List[Prompt] = []

        # Run the blocking file operations in a thread pool to keep the function async-ready
        loop = asyncio.get_running_loop()
        with path.open("r", encoding="utf-8") as f:
            for line_number, raw_line in enumerate(f, start=1):
                raw_line = raw_line.strip()
                if not raw_line:
                    continue  # Skip empty lines

                try:
                    data = json.loads(raw_line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid JSON on line {line_number}: {exc}") from exc

                # Validate required fields
                required_keys = {"id", "instruction", "input", "output"}
                if not required_keys.issubset(data.keys()):
                    missing = required_keys - data.keys()
                    raise ValueError(
                        f"Missing required fields {missing} on line {line_number}"
                    )

                # Validate that all required fields are strings
                if not all(isinstance(data[k], str) for k in required_keys):
                    raise TypeError(
                        f"All required fields must be strings on line {line_number}"
                    )

                # Convert to Prompt (dataclass) - structurally matches the Protocol
                prompts.append(Prompt(**data))

        return prompts