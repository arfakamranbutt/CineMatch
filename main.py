from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

from utils.loader import load_movies, load_app_users, save_app_users
from utils.validator import validate_signup, validate_login
from engine.search import search_by_title, filter_by_genre, all_genres
from engine.recommender import Recommender
from models.user import User

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-this-later"  # fine for a learning project

MOVIES = load_movies()
GENRES = all_genres(MOVIES)
recommender = Recommender(MOVIES, GENRES)


def get_current_user():
    if "username" not in session:
        return None
    users = load_app_users()
    data = users.get(session["username"])
    return User.from_dict(data) if data else None


def save_user(user):
    users = load_app_users()
    users[user.username] = user.to_dict()
    save_app_users(users)


@app.route("/")
def index():
    return redirect(url_for("home")) if "username" in session else redirect(url_for("login"))


@app.route("/signup", methods=["GET", "POST"])
def signup():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        users = load_app_users()
        ok, error = validate_signup(username, password, users)
        if ok:
            new_user = User(username, generate_password_hash(password))
            save_user(new_user)
            session["username"] = username
            return redirect(url_for("home"))
    return render_template("signup.html", error=error)


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        users = load_app_users()
        ok, error = validate_login(username, password, users)
        if ok:
            if check_password_hash(users[username]["password_hash"], password):
                session["username"] = username
                return redirect(url_for("home"))
            error = "Incorrect password."
    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/home")
def home():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    recommendations = recommender.recommend(user, k=10)
    top_genres = recommender.top_genres(user, n=5)
    recently_watched = [MOVIES[mid] for mid in list(user.watched)[-6:] if mid in MOVIES]
    return render_template(
        "home.html",
        user=user,
        recommendations=recommendations,
        top_genres=top_genres,
        recently_watched=recently_watched,
    )


@app.route("/explore")
def explore():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    query = request.args.get("q", "").strip()
    genre = request.args.get("genre", "").strip()
    if query:
        results = search_by_title(query, MOVIES)
    elif genre:
        results = filter_by_genre(genre, MOVIES)
    else:
        results = list(MOVIES.values())[:30]
    return render_template(
        "explore.html", user=user, movies=results, genres=GENRES, query=query, selected_genre=genre
    )


@app.route("/my-list")
def my_list():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    items = []
    for movie_id, info in user.watchlist.items():
        movie = MOVIES.get(movie_id)
        if movie:
            items.append((movie, info["watched"]))
    return render_template("my_list.html", user=user, items=items)


@app.route("/my-list/add/<movie_id>")
def add_to_list(movie_id):
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    user.add_to_watchlist(movie_id)
    save_user(user)
    return redirect(request.referrer or url_for("explore"))


@app.route("/my-list/toggle/<movie_id>")
def toggle_watched(movie_id):
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    if user.watchlist.get(movie_id, {}).get("watched"):
        user.unmark_watched(movie_id)
    else:
        user.mark_watched(movie_id)
    save_user(user)
    return redirect(url_for("my_list"))


@app.route("/profile")
def profile():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    top_genres = recommender.top_genres(user, n=5)
    recently_watched = [MOVIES[mid] for mid in list(user.watched)[-10:] if mid in MOVIES]
    return render_template("profile.html", user=user, top_genres=top_genres, recently_watched=recently_watched)


if __name__ == "__main__":
    app.run(debug=True)
