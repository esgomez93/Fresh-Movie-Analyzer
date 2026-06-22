from dataclasses import dataclass


@dataclass
class Movie:
    id: int
    rating: float
    title: str
    certified_fresh: bool


def parse_movies(movie_list: list[list]) -> list[Movie]:
    """Convert raw list-of-lists rows into Movie objects."""
    movies = []
    for index, row in enumerate(movie_list):
        if len(row) != 4:
            raise ValueError(
                f"Row {index} must have exactly 4 fields "
                f"(id, rating, title, certified_fresh), got {len(row)}"
            )

        movie_id, rating, title, certified_fresh = row

        if not isinstance(movie_id, int):
            raise TypeError(f"Row {index}: id must be int, got {type(movie_id).__name__}")
        if not isinstance(rating, (int, float)):
            raise TypeError(f"Row {index}: rating must be numeric, got {type(rating).__name__}")
        if not isinstance(title, str):
            raise TypeError(f"Row {index}: title must be str, got {type(title).__name__}")
        if not isinstance(certified_fresh, bool):
            raise TypeError(
                f"Row {index}: certified_fresh must be bool, got {type(certified_fresh).__name__}"
            )

        movies.append(
            Movie(
                id=movie_id,
                rating=float(rating),
                title=title,
                certified_fresh=certified_fresh,
            )
        )

    return movies


def get_top_certified_fresh_movies(movie_list: list[list], limit: int = 10) -> list[Movie]:
    """
    Return up to `limit` highest-rated movies where certified_fresh is True.

    Assumption: when ratings tie, order among tied movies is not significant.
    """
    if limit < 0:
        raise ValueError("limit must be non-negative")

    movies = parse_movies(movie_list)
    certified_movies = [movie for movie in movies if movie.certified_fresh]

    return sorted(certified_movies, key=lambda movie: movie.rating, reverse=True)[:limit]


if __name__ == "__main__":
    movie_list = [
        [1, 9.0, "Interstellar", True],
        [2, 8.5, "Fast and the Furious", True],
        [3, 7.2, "Example Movie", False],
        [4, 9.3, "Top Movie", True],
    ]

    top_movies = get_top_certified_fresh_movies(movie_list)
    print("Top certified fresh movies:")
    for movie in top_movies:
        print(movie)
