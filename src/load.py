"""Чтение выгрузки. Для каждого номера берём первую корректную запись."""
import csv


def clean(source):
    reader = csv.DictReader(source, delimiter=";")
    fields = ["attempt", "student", "score"]
    if reader.fieldnames != fields:
        raise ValueError("Ожидается заголовок attempt;student;score")
    scores = {}
    skipped = 0
    for row in reader:
        try:
            i, student, score = (int(row[k]) for k in fields)
        except (TypeError, ValueError):
            skipped += 1
            continue
        if (None in row or i <= 0 or i in scores or
                not 1 <= student <= 999999 or not 0 <= score <= 10):
            skipped += 1
            continue
        scores[i] = score
    return scores, skipped
