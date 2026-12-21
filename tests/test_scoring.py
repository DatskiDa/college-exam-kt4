import pytest

from src.scoring import calculate_score


RULES = {1: ("А", 2), 2: ("Б", 3), 3: ("В", 5)}


def test_all_correct():
    assert calculate_score({1: "А", 2: "Б", 3: "В"}, RULES) == 10


def test_wrong_answer():
    assert calculate_score({1: "А", 2: "В", 3: "В"}, RULES) == 7


def test_skipped_question():
    assert calculate_score({1: "А", 3: "В"}, RULES) == 7


def test_empty_attempt():
    assert calculate_score({}, RULES) == 0


def test_repeatable_score():
    answers = {2: "Б"}
    assert calculate_score(answers, RULES) == 3
    assert calculate_score(answers, RULES) == 3


def test_unknown_question():
    with pytest.raises(KeyError, match="Неизвестный вопрос 4"):
        calculate_score({4: "А"}, RULES)


@pytest.mark.parametrize("points", [-1, 1.5, True])
def test_invalid_points(points):
    with pytest.raises(ValueError, match="Некорректные баллы"):
        calculate_score({1: "А"}, {1: ("А", points)})
