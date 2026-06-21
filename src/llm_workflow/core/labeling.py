"""Pure helpers for normalizing raw model output into a known label."""

from __future__ import annotations

from collections.abc import Sequence

UNKNOWN_LABEL = "unknown"


def parse_label(raw: str, labels: Sequence[str]) -> str:
    """Map a raw model response to one of the allowed labels.

    Matching is case-insensitive: an exact match wins, otherwise the first
    label that appears as a substring is used.

    Args:
        raw: Raw text returned by the model.
        labels: Allowed labels, in priority order.

    Returns:
        A label from ``labels``, or ``"unknown"`` if none matches.
    """
    text = raw.strip().lower()
    for label in labels:
        if label.lower() == text:
            return label
    for label in labels:
        if label.lower() in text:
            return label
    return UNKNOWN_LABEL
