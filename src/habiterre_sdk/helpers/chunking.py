"""Split large field lists so each order stays within the API limit."""

from collections.abc import Sequence
from typing import TypeVar

MAX_FIELDS_PER_ORDER = 1000

FieldT = TypeVar("FieldT")


def chunk_fields(fields: Sequence[FieldT], size: int = MAX_FIELDS_PER_ORDER) -> list[list[FieldT]]:
    """Split fields into lists of at most `size` items, one list per order."""
    if not 0 < size <= MAX_FIELDS_PER_ORDER:
        raise ValueError(f"size must be between 1 and {MAX_FIELDS_PER_ORDER}")
    return [list(fields[start : start + size]) for start in range(0, len(fields), size)]
