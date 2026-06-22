# Certified Fresh Movie Analyzer

A small Python solution for a movie data assessment. It refactors raw list-of-lists movie rows into typed `Movie` objects and returns the highest-rated certified-fresh titles.

## What it does

Given input like:

```python
movie_list = [
    [1, 9.0, "Interstellar", True],
    [2, 8.5, "Fast and the Furious", True],
    [3, 7.2, "Example Movie", False],
    [4, 9.3, "Top Movie", True],
]
```

the analyzer:

1. Parses each row into a `Movie` dataclass
2. Filters movies where `certified_fresh` is `True`
3. Sorts by `rating` descending
4. Returns up to 10 results

## Requirements

- Python 3.10+
- Standard library only (no pandas, SQL, or external dependencies)

## Project structure

```text
.
├── movie_analyzer.py       # Main solution
├── test_movie_analyzer.py  # Unit tests
└── README.md
```

## Run locally

```bash
python3 movie_analyzer.py
```

Example output:

```text
Top certified fresh movies:
Movie(id=4, rating=9.3, title='Top Movie', certified_fresh=True)
Movie(id=1, rating=9.0, title='Interstellar', certified_fresh=True)
Movie(id=2, rating=8.5, title='Fast and the Furious', certified_fresh=True)
```

## Run tests

```bash
python3 -m unittest test_movie_analyzer.py -v
```

## Design notes

- **Dataclass over raw lists:** named fields are easier to read, validate, and maintain than index-based access like `row[2]`
- **Validation in `parse_movies`:** catches malformed rows early with clear errors
- **Edge cases covered:** empty input, fewer than 10 matches, custom `limit`, and invalid data

## API

```python
from movie_analyzer import Movie, parse_movies, get_top_certified_fresh_movies

movies = parse_movies(movie_list)
top_movies = get_top_certified_fresh_movies(movie_list, limit=10)
```
