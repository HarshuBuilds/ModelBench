"""Skeleton for comparing different models."""

from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseModelComparer(ABC):
    """Abstract base class for model comparison logic."""

    @abstractmethod
    def compare(self, model1: Any, model2: Any) -> Dict[str, Any]:
        """Compare two models and return a dictionary of results."""
        raise NotImplementedError


class AccuracyComparer(BaseModelComparer):
    """Example concrete comparer based on accuracy metric."""

    def compare(self, model1: Any, model2: Any) -> Dict[str, Any]:
        # TODO: Implement actual comparison logic here
        return {
            "model1_accuracy": 0.0,
            "model2_accuracy": 0.0,
            "difference": 0.0,
        }


def compare_models(model1: Any, model2: Any, metric: str = "accuracy") -> Dict[str, Any]:
    """
    High‑level helper to compare two models using the requested metric.

    Parameters
    ----------
    model1 : Any
        The first model instance to compare.
    model2 : Any
        The second model instance to compare.
    metric : str, optional
        The metric to use for comparison (default is "accuracy").

    Returns
    -------
    Dict[str, Any]
        Dictionary containing comparison results.
    """
    # Factory pattern could be used here; placeholder implementation:
    comparer = _get_comparer(metric)
    if comparer is None:
        raise ValueError(f"Unsupported comparison metric: {metric!r}")
    return comparer.compare(model1, model2)


def _get_comparer(metric: str) -> BaseModelComparer | None:
    """
    Return an appropriate comparer class based on the metric name.

    Parameters
    ----------
    metric : str
        Name of the metric (e.g., "accuracy").

    Returns
    -------
    BaseModelComparer | None
        The corresponding comparer class, or ``None`` if not found.
    """
    switch: Dict[str, type[BaseModelComparer]] = {
        "accuracy": AccuracyComparer,
        # Add other metric comparers here as needed
    }
    return switch.get(metric)


# -------------------------------------------------------------------------
# Example usage (commented out):
# if __name__ == "__main__":
#     # Mock model objects for quick demonstration
#     class MockModel:
#         def __init__(self, accuracy: float):
#             self.accuracy = accuracy
#
#     m1 = MockModel(0.85)
#     m2 = MockModel(0.78)
#
#     result = compare_models(m1, m2, metric="accuracy")
#     print(result)