
from app import get_random_movie


def test_random_movie_returns_comedy():
    movie = get_random_movie("Comedy")
    assert movie in ["Home Alone", "Mean Girls"]


def test_random_movie_case_insensitive():
    movie = get_random_movie("comedy")
    assert movie in ["Home Alone", "Mean Girls"]


def test_random_movie_unknown_genre():
    movie = get_random_movie("Horror")
    assert movie is None
