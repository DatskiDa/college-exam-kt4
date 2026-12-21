"""Попытка длится пять минут. Все сроки проверяются на сервере."""
import json
import time

from .scoring import calculate_score
from .storage import load_attempt

QUESTIONS = {
    "1": ("Сколько будет 12 × 4?", ["48", "46", "36"]),
    "2": ("Сколько бит в одном байте?", ["4", "8", "16"]),
    "3": ("Чему равен x, если 3x + 2 = 17?", ["3", "4", "5"]),
}
RULES = {"1": ("А", 2), "2": ("Б", 3), "3": ("В", 5)}


def start(db, student):
    if not 1 <= student <= 999999:
        raise ValueError("Номер участника должен быть от 1 до 999999")
    with db:
        return db.execute("INSERT INTO attempts(student, deadline) "
                          "VALUES (?, ?)", (student, int(time.time()) + 300)
                          ).lastrowid


def update(db, number, question=None, choice=None, finish=False):
    with db:
        db.execute("BEGIN IMMEDIATE")
        row = load_attempt(db, number)
        if row["score"] is not None:
            return row
        answers = json.loads(row["answers"])
        if time.time() >= row["deadline"] or finish:
            score = calculate_score(answers, RULES)
            db.execute("UPDATE attempts SET score=? WHERE id=?",
                       (score, number))
        elif question is not None:
            if question not in RULES or choice not in ("А", "Б", "В"):
                raise ValueError("Недопустимый ответ")
            answers[question] = choice
            db.execute("UPDATE attempts SET answers=? WHERE id=?",
                       (json.dumps(answers), number))
        return load_attempt(db, number)


def expire(db):
    for row in db.execute("SELECT id FROM attempts WHERE score IS NULL "
                          "AND deadline<=?", (int(time.time()),)).fetchall():
        update(db, row["id"])
