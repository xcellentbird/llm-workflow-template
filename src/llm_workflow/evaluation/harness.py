"""Offline evaluation harness for the classification workflow."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from llm_workflow.application.classify_documents.usecase import label_documents
from llm_workflow.core.domain import Document
from llm_workflow.core.ports import LLMProvider, PromptRepository
from llm_workflow.evaluation.metrics import accuracy


@dataclass(frozen=True, slots=True)
class EvalExample:
    """A single labeled example.

    Attributes:
        text: Document text.
        expected: Ground-truth label.
    """

    text: str
    expected: str


@dataclass(frozen=True, slots=True)
class EvalReport:
    """Result of an offline evaluation run.

    Attributes:
        accuracy: Fraction of correctly predicted labels.
        total: Number of examples evaluated.
    """

    accuracy: float
    total: int


async def evaluate_classification(
    examples: Sequence[EvalExample],
    *,
    labels: Sequence[str],
    provider: LLMProvider,
    prompts: PromptRepository,
    batch_size: int = 8,
    max_attempts: int = 3,
) -> EvalReport:
    """Evaluate the classification workflow against labeled examples.

    Args:
        examples: Labeled evaluation examples.
        labels: Allowed labels.
        provider: LLM provider port (use a fake for deterministic CI runs).
        prompts: Prompt repository.
        batch_size: Maximum number of concurrent provider calls per batch.
        max_attempts: Retry budget per provider call.

    Returns:
        An :class:`EvalReport` with accuracy and example count.
    """
    documents = [Document(id=str(i), text=ex.text) for i, ex in enumerate(examples)]
    labeled = await label_documents(
        documents,
        labels=labels,
        provider=provider,
        prompts=prompts,
        batch_size=batch_size,
        max_attempts=max_attempts,
    )
    predicted = [item.label for item in labeled]
    expected = [ex.expected for ex in examples]
    return EvalReport(accuracy=accuracy(predicted, expected), total=len(examples))
