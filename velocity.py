"""Movie popularity baseline for a stream of interactions."""

from collections import Counter
from collections.abc import Iterable


def popular_movies(movie_ids: Iterable[int], k: int) -> list[int]:
    """Rank by descending interaction count, breaking ties by movie ID."""
    if k < 0:
        raise ValueError("k must be nonnegative")
    counts = Counter(movie_ids)
    return sorted(counts, key=lambda movie: (-counts[movie], movie))[:k]
