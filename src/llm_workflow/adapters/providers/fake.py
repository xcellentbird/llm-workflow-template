"""In-memory fake LLM provider for deterministic tests and demos."""

from __future__ import annotations

from collections.abc import Mapping

from llm_workflow.core.errors import TransientProviderError


class FakeProvider:
    """Deterministic provider that returns labels based on prompt content.

    Args:
        responses: Mapping of substring -> label. The first substring found in
            the prompt determines the response.
        fail_first: Number of initial calls that raise
            :class:`TransientProviderError` (to exercise retry logic).
    """

    def __init__(self, responses: Mapping[str, str] | None = None, *, fail_first: int = 0) -> None:
        self._responses = dict(responses or {})
        self._fail_first = fail_first
        self.calls = 0

    async def complete(self, prompt: str, *, temperature: float = 0.0) -> str:
        """Return a canned label for the prompt.

        Args:
            prompt: Rendered prompt text.
            temperature: Ignored; present to satisfy the provider port.

        Returns:
            The mapped label, or ``"unknown"`` if nothing matches.

        Raises:
            TransientProviderError: For the first ``fail_first`` calls.
        """
        self.calls += 1
        if self.calls <= self._fail_first:
            raise TransientProviderError("simulated transient failure")
        for needle, label in self._responses.items():
            if needle in prompt:
                return label
        return "unknown"
