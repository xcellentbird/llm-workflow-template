"""Domain value objects for the document-classification workflow."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Document:
    """An input document to classify.

    Attributes:
        id: Stable identifier for the document.
        text: Raw text content to be classified.
    """

    id: str
    text: str


@dataclass(frozen=True, slots=True)
class LabeledDocument:
    """A document paired with its assigned label.

    Attributes:
        id: Identifier of the source document.
        label: Label assigned by the workflow.
    """

    id: str
    label: str


@dataclass(frozen=True, slots=True)
class ClassificationReport:
    """Aggregated result of a classification run.

    Attributes:
        counts: Number of documents per label.
        total: Total number of documents processed.
    """

    counts: Mapping[str, int]
    total: int
