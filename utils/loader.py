import csv
import json
import os
from models.movie import Movie

USERS_PATH = os.path.join("data", "users.json")


def load_movies(path=os.path.join("data", "movies.csv")):
    """Reads MovieLens's movies.csv into a dict: movie_id -> Movie.
    Also splits the year out of titles like 'Toy Story (1995)'."""
    movies = {}
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            movie_id = row["movieId"]
            title_raw = row["title"]
            genres_raw = row["genres"]
            genres = [] if genres_raw == "(no genres listed)" else genres_raw.split("|")

            year = None
            title = title_raw
            if title_raw.endswith(")") and "(" in title_raw:
                try:
                    year = int(title_raw[title_raw.rfind("(") + 1: title_raw.rfind(")")])
                    title = title_raw[: title_raw.rfind("(")].strip()
                except ValueError:
                    pass

            movies[movie_id] = Movie(movie_id, title, genres, year)
    return movies


def load_app_users():
    """Loads our own app accounts (signup/login), NOT MovieLens users.
    Returns a plain dict: username -> user_dict (see User.to_dict)."""
    if not os.path.exists(USERS_PATH):
        return {}
    with open(USERS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_app_users(users_dict):
    os.makedirs(os.path.dirname(USERS_PATH), exist_ok=True)
    with open(USERS_PATH, "w", encoding="utf-8") as f:
        json.dump(users_dict, f, indent=2)
