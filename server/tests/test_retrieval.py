from retrieval import cosine_similarity, dot_product, magnitude
import pytest


def test_cosine_similarity():
    assert cosine_similarity([3,4], [6,8]) == pytest.approx(1)

def test_dot_product():
    assert dot_product([3,4], [6,8]) == pytest.approx(50)

def test_magitude():
    assert magnitude([3,4]) == pytest.approx(5)

def test_cosine_similarity_with_numbers_to_get_0():
    assert cosine_similarity([1,0], [0,1]) == pytest.approx(0)

def test_cosine_similarity_with_numbers_to_get_negative_1():
    assert cosine_similarity([1,0], [-1,0]) == pytest.approx(-1)

def test_cosine_similarity_with_numbers_to_get_negative_1():

    assert cosine_similarity([1,2], [3,4]) == cosine_similarity([3,4], [1,2])
