import math


def build_genre_vector(genres, all_genres):
    """Turns a set of genres into a 0/1 vector, in the order of all_genres.
    e.g. genres={'Comedy','Action'}, all_genres=['Action','Comedy','Drama']
         -> [1, 1, 0]
    """
    return [1 if g in genres else 0 for g in all_genres]


def cosine_similarity(vec1, vec2):
    """Standard cosine similarity: how 'aligned' two vectors are,
    regardless of magnitude. Returns a value between 0 and 1 here
    since our vectors only have non-negative entries.
    """
    dot = sum(a * b for a, b in zip(vec1, vec2))
    mag1 = math.sqrt(sum(a * a for a in vec1))
    mag2 = math.sqrt(sum(b * b for b in vec2))
    if mag1 == 0 or mag2 == 0:
        return 0.0
    return dot / (mag1 * mag2)
