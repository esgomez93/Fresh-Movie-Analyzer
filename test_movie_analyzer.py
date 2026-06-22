import unittest

from movie_analyzer import Movie, get_top_certified_fresh_movies, parse_movies


class TestParseMovies(unittest.TestCase):
    def test_parses_valid_rows(self):
        movies = parse_movies([[1, 9.0, "Interstellar", True]])
        self.assertEqual(movies, [Movie(1, 9.0, "Interstellar", True)])

    def test_rejects_wrong_number_of_fields(self):
        with self.assertRaises(ValueError):
            parse_movies([[1, 9.0, "Interstellar"]])

    def test_rejects_invalid_types(self):
        with self.assertRaises(TypeError):
            parse_movies([[1, 9.0, "Interstellar", "yes"]])


class TestGetTopCertifiedFreshMovies(unittest.TestCase):
    SAMPLE_DATA = [
        [1, 9.0, "Interstellar", True],
        [2, 8.5, "Fast and the Furious", True],
        [3, 7.2, "Example Movie", False],
        [4, 9.3, "Top Movie", True],
    ]

    def test_returns_only_certified_fresh(self):
        results = get_top_certified_fresh_movies(self.SAMPLE_DATA)
        self.assertTrue(all(movie.certified_fresh for movie in results))
        self.assertNotIn("Example Movie", [movie.title for movie in results])

    def test_sorts_by_rating_descending(self):
        results = get_top_certified_fresh_movies(self.SAMPLE_DATA)
        ratings = [movie.rating for movie in results]
        self.assertEqual(ratings, sorted(ratings, reverse=True))

    def test_returns_expected_top_order(self):
        results = get_top_certified_fresh_movies(self.SAMPLE_DATA)
        self.assertEqual(
            [movie.title for movie in results],
            ["Top Movie", "Interstellar", "Fast and the Furious"],
        )

    def test_limits_to_ten_results(self):
        data = [[i, float(i), f"Movie {i}", True] for i in range(20)]
        results = get_top_certified_fresh_movies(data)
        self.assertEqual(len(results), 10)
        self.assertEqual(results[0].rating, 19.0)

    def test_returns_fewer_than_ten_when_not_enough_movies(self):
        results = get_top_certified_fresh_movies(self.SAMPLE_DATA)
        self.assertEqual(len(results), 3)

    def test_empty_input_returns_empty_list(self):
        self.assertEqual(get_top_certified_fresh_movies([]), [])

    def test_respects_custom_limit(self):
        results = get_top_certified_fresh_movies(self.SAMPLE_DATA, limit=2)
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0].title, "Top Movie")

    def test_rejects_negative_limit(self):
        with self.assertRaises(ValueError):
            get_top_certified_fresh_movies(self.SAMPLE_DATA, limit=-1)


if __name__ == "__main__":
    unittest.main()
