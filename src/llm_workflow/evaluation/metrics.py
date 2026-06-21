"""Pure evaluation metrics."""

from collections.abc import Sequence


def accuracy(predicted: Sequence[str], expected: Sequence[str]) -> float:
    """Return the fraction of predictions that match the expected labels.

    Args:
        predicted: Predicted labels.
        expected: Ground-truth labels (same length as ``predicted``).

    Returns:
        Accuracy in the range [0, 1]; 1.0 for empty input.

    Raises:
        ValueError: If the two sequences have different lengths.
    """
    if len(predicted) != len(expected):
        raise ValueError("predicted and expected must have the same length")
    if not expected:
        return 1.0
    correct = sum(1 for p, e in zip(predicted, expected, strict=True) if p == e)
    return correct / len(expected)
