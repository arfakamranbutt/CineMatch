class Movie:
    """Represents a single movie. Genres are stored as a set for fast
    membership checks and easy comparison (used a lot in similarity.py)."""

    def __init__(self, movie_id, title, genres, year=None):
        self.movie_id = movie_id
        self.title = title
        self.genres = set(genres) if genres else set()
        self.year = year

    def __repr__(self):
        return f"Movie({self.movie_id}, '{self.title}', genres={self.genres})"

    def __eq__(self, other):
        return isinstance(other, Movie) and self.movie_id == other.movie_id

    def __hash__(self):
        # Lets Movie objects be used in sets/dicts (e.g. as heap items)
        return hash(self.movie_id)
