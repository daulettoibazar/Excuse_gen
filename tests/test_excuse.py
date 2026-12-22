from random import randint

import pytest

import excuse
from excuse import excuses, generate_excuse, get_excuse


def test_excuses_are_nonempty_strings():
    assert excuses
    assert all(isinstance(text, str) and text.strip() for text in excuses)


def test_valid_indices():
    for index, text in enumerate(excuses):
        assert get_excuse(index) == text


@pytest.mark.parametrize("index", [-1, len(excuses)])
def test_invalid_boundaries(index):
    assert get_excuse(index) == "No excuse found"


def test_out_of_range():
    index = len(excuses) - 1 + randint(1, 100)
    assert get_excuse(index) == "No excuse found"


def test_random_excuse():
    assert generate_excuse() in excuses


def test_avoids_previous_excuse(monkeypatch):
    monkeypatch.setattr(excuse, "excuses", ["first", "first", "second"])
    assert generate_excuse("first") == "second"


def test_single_excuse(monkeypatch):
    monkeypatch.setattr(excuse, "excuses", ["only"])
    assert generate_excuse("only") == "only"


def test_empty_list(monkeypatch):
    monkeypatch.setattr(excuse, "excuses", [])
    assert generate_excuse() == "No excuse found"
