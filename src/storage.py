"""Локальное хранилище учебных попыток."""
import sqlite3


def connect(path="exam.db"):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS attempts (
        id INTEGER PRIMARY KEY, student INTEGER NOT NULL,
        deadline INTEGER NOT NULL, answers TEXT DEFAULT '{}',
        score INTEGER)""")
    return db


def load_attempt(db, number):
    row = db.execute("SELECT * FROM attempts WHERE id=?", (number,)).fetchone()
    if row is None:
        raise ValueError("Попытка не найдена")
    return row


def list_completed_results(db):
    return db.execute("SELECT id, student, score FROM attempts "
                      "WHERE score IS NOT NULL ORDER BY id").fetchall()
