"""Tests for the pure chunking helper."""

import pytest
from hypothesis import given
from hypothesis import strategies as st

from llm_workflow.core.chunking import chunk


def test_chunk_splits_evenly() -> None:
    assert list(chunk([1, 2, 3, 4], 2)) == [[1, 2], [3, 4]]


def test_chunk_handles_remainder() -> None:
    assert list(chunk([1, 2, 3], 2)) == [[1, 2], [3]]


def test_chunk_rejects_invalid_size() -> None:
    with pytest.raises(ValueError, match="size"):
        list(chunk([1, 2, 3], 0))


@given(st.lists(st.integers()), st.integers(min_value=1, max_value=10))
def test_chunk_preserves_all_items(items: list[int], size: int) -> None:
    chunks = list(chunk(items, size))
    flattened = [item for batch in chunks for item in batch]
    assert flattened == items
    assert all(0 < len(batch) <= size for batch in chunks)
