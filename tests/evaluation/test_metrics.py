"""Tests for pure evaluation metrics."""

import pytest

from llm_workflow.evaluation.metrics import accuracy


def test_accuracy_all_correct() -> None:
    assert accuracy(["a", "b"], ["a", "b"]) == 1.0


def test_accuracy_half() -> None:
    assert accuracy(["a", "x"], ["a", "b"]) == 0.5


def test_accuracy_empty_is_one() -> None:
    assert accuracy([], []) == 1.0


def test_accuracy_length_mismatch() -> None:
    with pytest.raises(ValueError, match="same length"):
        accuracy(["a"], ["a", "b"])
