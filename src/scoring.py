"""Подсчёт баллов за вступительный экзамен."""


def calculate_score(answers, scoring_rules):
    """Вернуть сумму баллов за верные ответы.

    answers связывает номер вопроса с выбранным вариантом.
    scoring_rules связывает номер с парой (верный вариант, баллы).
    Пропущенный вопрос даёт ноль. Неизвестный номер вызывает
    KeyError, некорректное число баллов вызывает ValueError.
    """
    for number in answers:
        if number not in scoring_rules:
            raise KeyError(f"Неизвестный вопрос {number}")

    total = 0
    for number, (correct, points) in scoring_rules.items():
        if type(points) is not int or points < 0:
            raise ValueError(f"Некорректные баллы за вопрос {number}")
        if number in answers and answers[number] == correct:
            total += points
    return total
