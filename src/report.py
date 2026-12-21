"""Отчёт и две столбчатые диаграммы в автономном HTML."""
from collections import Counter
from html import escape

from .analyze import stats
from .interface import STYLE


def chart(pairs, maximum):
    bars = []
    for label, value in pairs:
        width = 100 * value / maximum
        bars.append(f'<div class="row"><span>{label}</span>'
                    f'<div><div class="bar" style="width:{width}%"></div>'
                    f'</div><b>{value}</b></div>')
    return "".join(bars)


def render(scores, skipped):
    count, avg, low, high = stats(scores)
    above = sum(value > avg for value in scores.values())
    text = (f"Попыток: {count}. Исключено строк: {skipped}.\n"
            f"Средний балл: {avg:.2f}. Минимум: {low}. Максимум: {high}.\n"
            f"Выше среднего набрали в {above} из {count} попыток. "
            f"Размах баллов: {high - low}.")
    freq = Counter(scores.values())
    first = chart(scores.items(), 10)
    second = chart([(i, freq[i]) for i in range(11)], max(freq.values()))
    css = (".row{display:grid;grid-template-columns:80px 1fr 50px;"
           "align-items:center;gap:12px}.bar{background:#007566;height:15px}"
           "article:last-child .bar{background:#365597}")
    html = (f'<!doctype html><html lang="ru"><meta charset="utf-8">'
            f'<title>Итоги экзамена</title><style>{STYLE}{css}</style>'
            f'<h1>Итоги экзамена</h1><p>{escape(text)}</p>'
            f'<article><h2>Балл по номеру попытки</h2>{first}</article>'
            f'<article><h2>Число попыток по баллам</h2>{second}</article>'
            '</html>')
    return text, html
