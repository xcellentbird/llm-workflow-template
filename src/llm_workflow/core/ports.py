"""Ports (interfaces) the application depends on; adapters implement them."""

from __future__ import annotations

from typing import Protocol

from llm_workflow.core.domain import ClassificationReport


class LLMProvider(Protocol):
    """Abstraction over an LLM backend."""

    async def complete(self, prompt: str, *, temperature: float = 0.0) -> str:
        """Return the model completion for a prompt.

        Args:
            prompt: Fully rendered prompt text.
            temperature: Sampling temperature; 0.0 keeps output deterministic.

        Returns:
            The model's text response.
        """
        ...


class PromptRepository(Protocol):
    """Resolves prompt templates by key."""

    def get(self, key: str) -> str:
        """Return the prompt template registered under a key.

        Args:
            key: Prompt identifier such as ``"classify_documents/classify"``.

        Returns:
            The raw template text containing ``{placeholder}`` fields.
        """
        ...


class ResultSink(Protocol):
    """Persists workflow results."""

    def save(self, report: ClassificationReport) -> None:
        """Persist a classification report.

        Args:
            report: The report to store.
        """
        ...
