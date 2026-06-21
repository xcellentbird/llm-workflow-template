"""Pure reduce step: aggregate labeled documents into a report."""

from __future__ import annotations

from collections.abc import Iterable

from llm_workflow.core.domain import ClassificationReport, LabeledDocument


def tally_labels(items: Iterable[LabeledDocument]) -> ClassificationReport:
    """Count labels across documents.

    Args:
        items: Labeled documents to aggregate.

    Returns:
        A report with per-label counts and the total document count.
    """
    counts: dict[str, int] = {}
    total = 0
    for item in items:
        counts[item.label] = counts.get(item.label, 0) + 1
        total += 1
    return ClassificationReport(counts=counts, total=total)
