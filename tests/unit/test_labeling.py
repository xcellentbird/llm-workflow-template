"""Tests for the pure label parser."""

from llm_workflow.core.labeling import parse_label

LABELS = ["positive", "negative", "neutral"]


def test_parse_exact_match() -> None:
    assert parse_label("positive", LABELS) == "positive"


def test_parse_is_case_insensitive() -> None:
    assert parse_label("  POSITIVE \n", LABELS) == "positive"


def test_parse_substring_match() -> None:
    assert parse_label("the label is negative here", LABELS) == "negative"


def test_parse_unknown_when_no_match() -> None:
    assert parse_label("banana", LABELS) == "unknown"
