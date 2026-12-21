from statistics import mean


def stats(scores):
    if not scores:
        raise ValueError("Нет корректных результатов")
    values = list(scores.values())
    return len(values), mean(values), min(values), max(values)
