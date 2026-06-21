"""Classify documents: a map-reduce workflow over an LLM provider."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable, Sequence

from tenacity import (
    AsyncRetrying,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)

from llm_workflow.core.aggregate import tally_labels
from llm_workflow.core.chunking import chunk
from llm_workflow.core.domain import ClassificationReport, Document, LabeledDocument
from llm_workflow.core.errors import TransientProviderError
from llm_workflow.core.labeling import parse_label
from llm_workflow.core.ports import LLMProvider, PromptRepository, ResultSink

PROMPT_KEY = "classify_documents/classify"


async def _retry_call(func: Callable[[], Awaitable[str]], *, max_attempts: int) -> str:
    """Call an async function with exponential-backoff retries.

    Retries only on :class:`TransientProviderError`.

    Args:
        func: Zero-argument async callable to execute.
        max_attempts: Maximum number of attempts.

    Returns:
        The successful result of ``func``.
    """
    async for attempt in AsyncRetrying(
        stop=stop_after_attempt(max_attempts),
        wait=wait_exponential(multiplier=0.001, max=0.05),
        retry=retry_if_exception_type(TransientProviderError),
        reraise=True,
    ):
        with attempt:
            return await func()
    raise AssertionError("unreachable")  # pragma: no cover


async def _classify_one(
    document: Document,
    *,
    template: str,
    labels: Sequence[str],
    provider: LLMProvider,
    max_attempts: int,
) -> LabeledDocument:
    """Classify a single document via the provider.

    Args:
        document: The document to classify.
        template: Prompt template with ``{labels}`` and ``{text}`` fields.
        labels: Allowed labels.
        provider: LLM provider port.
        max_attempts: Retry budget for the provider call.

    Returns:
        The document paired with its parsed label.
    """
    prompt = template.format(labels=", ".join(labels), text=document.text)

    async def _call() -> str:
        return await provider.complete(prompt)

    raw = await _retry_call(_call, max_attempts=max_attempts)
    return LabeledDocument(id=document.id, label=parse_label(raw, labels))


async def label_documents(
    documents: Sequence[Document],
    *,
    labels: Sequence[str],
    provider: LLMProvider,
    prompts: PromptRepository,
    batch_size: int = 8,
    max_attempts: int = 3,
) -> list[LabeledDocument]:
    """Run the map step: label each document, preserving input order.

    Documents are processed in batches (bounded memory / concurrency); within a
    batch, provider calls run concurrently.

    Args:
        documents: Documents to classify.
        labels: Allowed labels.
        provider: LLM provider port.
        prompts: Prompt repository used to resolve the template.
        batch_size: Maximum number of concurrent provider calls per batch.
        max_attempts: Retry budget per provider call.

    Returns:
        Labeled documents in the same order as the input.
    """
    template = prompts.get(PROMPT_KEY)
    labeled: list[LabeledDocument] = []
    for batch in chunk(documents, batch_size):
        tasks = [
            _classify_one(
                document,
                template=template,
                labels=labels,
                provider=provider,
                max_attempts=max_attempts,
            )
            for document in batch
        ]
        labeled.extend(await asyncio.gather(*tasks))
    return labeled


async def classify_documents(
    documents: Sequence[Document],
    *,
    labels: Sequence[str],
    provider: LLMProvider,
    prompts: PromptRepository,
    sink: ResultSink | None = None,
    batch_size: int = 8,
    max_attempts: int = 3,
) -> ClassificationReport:
    """Classify documents (map) and aggregate labels into a report (reduce).

    Args:
        documents: Documents to classify.
        labels: Allowed labels.
        provider: LLM provider port (LiteLLM-backed in production, fake in tests).
        prompts: Prompt repository used to resolve the template.
        sink: Optional result sink for persistence.
        batch_size: Maximum number of concurrent provider calls per batch.
        max_attempts: Retry budget per provider call.

    Returns:
        The aggregated classification report.
    """
    labeled = await label_documents(
        documents,
        labels=labels,
        provider=provider,
        prompts=prompts,
        batch_size=batch_size,
        max_attempts=max_attempts,
    )
    report = tally_labels(labeled)
    if sink is not None:
        sink.save(report)
    return report
