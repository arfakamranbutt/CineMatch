class User:
    """Represents an app account (not a MovieLens dataset user).

    watched:   set of movie_ids the user has actually watched
    watchlist: dict of movie_id -> {"watched": bool}
               (a movie can be on the list before it's watched)
    """

    def __init__(self, username, password_hash):
        self.username = username
        self.password_hash = password_hash
        self.watched = set()
        self.watchlist = {}

    def add_to_watchlist(self, movie_id):
        if movie_id not in self.watchlist:
            self.watchlist[movie_id] = {"watched": False}

    def mark_watched(self, movie_id):
        self.add_to_watchlist(movie_id)  # make sure it's tracked
        self.watchlist[movie_id]["watched"] = True
        self.watched.add(movie_id)

    def unmark_watched(self, movie_id):
        if movie_id in self.watchlist:
            self.watchlist[movie_id]["watched"] = False
        self.watched.discard(movie_id)

    def to_dict(self):
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "watched": list(self.watched),
            "watchlist": self.watchlist,
        }

    @staticmethod
    def from_dict(data):
        user = User(data["username"], data["password_hash"])
        user.watched = set(data.get("watched", []))
        user.watchlist = data.get("watchlist", {})
        return user
