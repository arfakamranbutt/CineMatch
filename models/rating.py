class Rating:
    """Simple data holder linking a user to a movie with a score.

    Not used by the MVP yet (we're doing content-based filtering off
    watched/watchlist for now). This is here for later, when we add
    collaborative filtering ("users like you also liked...") using
    MovieLens's ratings.csv.
    """

    def __init__(self, user_id, movie_id, score):
        self.user_id = user_id
        self.movie_id = movie_id
        self.score = score

    def __repr__(self):
        return f"Rating(user={self.user_id}, movie={self.movie_id}, score={self.score})"
