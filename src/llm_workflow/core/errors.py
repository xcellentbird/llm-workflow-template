"""Domain-level error types."""

from __future__ import annotations


class WorkflowError(Exception):
    """Base error for workflow failures."""


class TransientProviderError(WorkflowError):
    """Raised when an LLM provider call fails transiently and may be retried."""
