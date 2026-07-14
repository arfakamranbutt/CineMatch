def search_by_title(query, movies):
    """Simple substring search over movie titles (case-insensitive)."""
    query = query.lower().strip()
    return [m for m in movies.values() if query in m.title.lower()]


def filter_by_genre(genre, movies):
    return [m for m in movies.values() if genre in m.genres]


def all_genres(movies):
    """Collects the full set of genres present in the dataset, sorted
    alphabetically - used for filter buttons and for building genre
    vectors consistently across the app."""
    genres = set()
    for m in movies.values():
        genres.update(m.genres)
    return sorted(genres)
