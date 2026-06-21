"""Tests for the pure label-aggregation reduce step."""

from hypothesis import given
from hypothesis import strategies as st

from llm_workflow.core.aggregate import tally_labels
from llm_workflow.core.domain import LabeledDocument


def test_tally_counts_labels() -> None:
    items = [LabeledDocument("1", "a"), LabeledDocument("2", "a"), LabeledDocument("3", "b")]
    report = tally_labels(items)
    assert report.total == 3
    assert dict(report.counts) == {"a": 2, "b": 1}


@given(st.lists(st.tuples(st.text(min_size=1), st.sampled_from(["a", "b", "c"]))))
def test_tally_total_matches_input(rows: list[tuple[str, str]]) -> None:
    items = [LabeledDocument(id=doc_id, label=label) for doc_id, label in rows]
    report = tally_labels(items)
    assert report.total == len(rows)
    assert sum(report.counts.values()) == len(rows)
