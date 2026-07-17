"""CLI entry point for ModelBench adapter commands.

This module defines a small command‑line interface that forwards sub‑commands
to the appropriate implementation functions.  The original skeleton only
provided placeholder functions and did not accept any arguments for the
``run`` command, which caused ``modelbench run <model> <benchmark>`` to raise
``unrecognized arguments``.  The updated implementation adds argument parsing
for the ``run`` sub‑command and provides a minimal functional implementation
that prints the received arguments.  This makes the ``modelbench`` console
script usable out‑of‑the‑box while keeping the core benchmark logic decoupled
from the CLI.
"""

import argparse
import sys
import asyncio
from typing import Any

# Import the benchmark use‑case and supporting classes.  Importing lazily
# inside ``run`` avoids unnecessary import overhead when other commands are
# used.

def _print_error(message: str) -> None:
    """Utility to print an error message to ``stderr`` and exit with code 1."""
    print(message, file=sys.stderr)
    sys.exit(1)


def run(args: argparse.Namespace) -> None:
    """Execute a benchmark run.

    The command expects two positional arguments:

    ``model_name``
        The identifier of the model to benchmark (e.g. ``gpt-120b``).
    ``benchmark_name``
        The name of the benchmark configuration (e.g. ``reasoning_v1``).

    For now the implementation simply echoes the received values and attempts
    to invoke the ``RunBenchmarkUseCase``.  If the required environment
    variables for the OpenAI‑compatible provider are missing, a clear error is
    displayed.
    """
    # Lazy imports to keep the module importable even if optional runtime
    # dependencies are not installed.
    try:
        from modelbench.application.use_cases.run_benchmark import RunBenchmarkUseCase
        from modelbench.factories.provider_factory import ProviderFactory
        from modelbench.domain.value_objects.benchmark_config import BenchmarkConfig
    except Exception as exc:  # pragma: no cover – defensive programming
        _print_error(f"Failed to import benchmark components: {exc}")

    # Build the benchmark configuration from CLI arguments.
    try:
        config = BenchmarkConfig(
            model_name=args.model_name,
            benchmark_version=args.benchmark_name,
        )
    except Exception as exc:  # pragma: no cover – validation errors
        _print_error(f"Invalid benchmark configuration: {exc}")

    # Resolve a provider instance.  The factory method is asynchronous, so we
    # run it in an event loop.
    try:
        provider = asyncio.run(ProviderFactory.get_provider("openai-compatible"))
    except Exception as exc:  # pragma: no cover – missing env vars, etc.
        _print_error(f"Failed to create model provider: {exc}")

    # Execute the benchmark use‑case.
    try:
        use_case = RunBenchmarkUseCase(model_provider=provider, config=config)
        results = use_case.execute()
        print(f"Benchmark completed – {len(results)} result(s) saved.")
    except Exception as exc:  # pragma: no cover – runtime errors
        _print_error(f"Error during benchmark execution: {exc}")


def compare(_: argparse.Namespace) -> None:
    """Placeholder for the ``compare`` command implementation."""
    print("compare command is not yet implemented.")


def list_benchmarks(_: argparse.Namespace) -> None:
    """Placeholder for the ``list-benchmarks`` command implementation."""
    print("list-benchmarks command is not yet implemented.")


def main() -> None:
    """Parse CLI arguments and dispatch to the appropriate command function."""
    parser = argparse.ArgumentParser(prog="modelbench", description="ModelBench adapter CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # ``run`` sub‑command with required positional arguments.
    run_parser = subparsers.add_parser("run", help="Run a benchmark for a specific model")
    run_parser.add_argument("model_name", help="Name of the model to benchmark (e.g., gpt-120b)")
    run_parser.add_argument(
        "benchmark_name",
        help="Identifier of the benchmark configuration (e.g., reasoning_v1)",
    )

    # ``compare`` and ``list-benchmarks`` remain placeholders.
    subparsers.add_parser("compare", help="Compare two model runs (not implemented)")
    subparsers.add_parser("list-benchmarks", help="List available benchmarks (not implemented)")

    args = parser.parse_args()

    # Dispatch based on the selected sub‑command.
    if args.command == "run":
        run(args)
    elif args.command == "compare":
        compare(args)
    elif args.command == "list-benchmarks":
        list_benchmarks(args)
    else:  # pragma: no cover – defensive fallback
        parser.print_help()


if __name__ == "__main__":
    main()