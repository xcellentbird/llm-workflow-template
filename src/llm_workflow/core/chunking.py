"""Pure helpers for splitting work into batches."""

from collections.abc import Iterator, Sequence


def chunk[T](items: Sequence[T], size: int) -> Iterator[list[T]]:
    """Split a sequence into consecutive batches of at most ``size`` items.

    Args:
        items: The sequence to split.
        size: Maximum number of items per batch; must be >= 1.

    Yields:
        Lists of items, each with length between 1 and ``size``.

    Raises:
        ValueError: If ``size`` is less than 1.
    """
    if size < 1:
        raise ValueError("size must be >= 1")
    for start in range(0, len(items), size):
        yield list(items[start : start + size])
