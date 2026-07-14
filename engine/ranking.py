import heapq


def top_k(scored_items, k):
    """Greedily picks the k highest-scoring items using a heap.

    scored_items: list of (score, item) tuples
    Why a heap instead of sorting everything? Sorting the whole list is
    O(n log n). Using a heap to keep just the current best k is
    O(n log k) - faster when k is much smaller than n (which is the
    normal case: thousands of movies, top 10 recommendations).
    heapq.nlargest already does this heap-based selection internally.
    """
    return heapq.nlargest(k, scored_items, key=lambda pair: pair[0])
