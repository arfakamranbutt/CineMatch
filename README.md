# CineMatch

A movie recommendation web app built to practice OOP, Data Structures &
Algorithms (DSA), and Design & Analysis of Algorithms (DAA). ML comes later.

## How the recommendation works (v1)

1. **Taste profile**: count up the genres of everything a user has watched.
2. **Similarity**: compare every unwatched movie's genres to that taste
   profile using cosine similarity (`engine/similarity.py`).
3. **Greedy top-K selection**: use a heap to pick the highest-scoring
   movies without sorting the entire dataset (`engine/ranking.py`).

This is content-based filtering. Collaborative filtering (using
MovieLens's ratings.csv - "users like you also liked...") and real ML
are planned for later phases.

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Download the dataset: go to
   https://grouplens.org/datasets/movielens/ and download **ml-latest-small**
   (~100,000 ratings, ~9,000 movies - small enough to be fast, big enough
   to be meaningful).

3. Unzip it and copy `movies.csv` (and `ratings.csv`, for later) into the
   `data/` folder here.

4. Run the app:
   ```
   python main.py
   ```

5. Open `http://localhost:5000` in your browser.

## Project structure

- `models/` - OOP classes: `Movie`, `User`, `Rating`
- `engine/` - the algorithmic core: similarity, ranking, search, recommender
- `utils/` - CSV loading, JSON storage for accounts, input validation
- `templates/` + `static/` - the Flask web pages
- `data/` - put `movies.csv` here (not committed to git)
