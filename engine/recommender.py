from engine.similarity import build_genre_vector, cosine_similarity
from engine.ranking import top_k


class Recommender:
    """Content-based recommender: builds a 'taste vector' from a user's
    watched movies, scores every unwatched movie against it, and
    greedily returns the top K matches."""

    def __init__(self, movies, all_genres):
        self.movies = movies          # dict: movie_id -> Movie
        self.all_genres = all_genres  # sorted list of genre strings

    def build_user_taste_vector(self, user):
        if not user.watched:
            return None
        genre_counts = {g: 0 for g in self.all_genres}
        for movie_id in user.watched:
            movie = self.movies.get(movie_id)
            if movie:
                for genre in movie.genres:
                    genre_counts[genre] += 1
        return [genre_counts[g] for g in self.all_genres]

    def recommend(self, user, k=10):
        taste_vector = self.build_user_taste_vector(user)
        if taste_vector is None:
            return []

        scored = []
        for movie_id, movie in self.movies.items():
            if movie_id in user.watched:
                continue
            movie_vector = build_genre_vector(movie.genres, self.all_genres)
            score = cosine_similarity(taste_vector, movie_vector)
            if score > 0:
                scored.append((score, movie))

        return [movie for score, movie in top_k(scored, k)]

    def top_genres(self, user, n=5):
        taste_vector = self.build_user_taste_vector(user)
        if taste_vector is None:
            return []
        paired = list(zip(self.all_genres, taste_vector))
        paired.sort(key=lambda pair: pair[1], reverse=True)
        return [genre for genre, count in paired if count > 0][:n]
