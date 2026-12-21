"""HTML для локальной демонстрации."""
import json
import time

from .exam import QUESTIONS

STYLE = """
body{margin:5vh auto;max-width:840px;padding:0 18px;background:#eef4f6;
font:18px/1.45 'Segoe UI',sans-serif;color:#143245}
article{background:white;border-radius:15px;padding:20px;margin:14px 0}
button,input,a{display:inline-block;font:inherit;padding:9px 16px;
border:1px solid #bed2d8;border-radius:9px;background:white;color:#10495a;
text-decoration:none;margin:4px;cursor:pointer}
button:hover,a:hover,.on{background:#006859;color:white}
td,th{padding:8px 24px;text-align:left;border-bottom:1px solid #cedfe1}
small{color:#146659} meter{width:55%}
"""


def page(body):
    return (f'<!doctype html><html lang="ru"><meta charset="utf-8">'
            f'<title>Вступительный экзамен</title><style>{STYLE}</style>'
            '<a href="/">Экзамен</a><a href="/results">Результаты</a>'
            f'{body}</html>')


def home(rows):
    links = "".join(f'<a href="/exam?id={r[0]}">№ {r[0]} · участник '
                    f'{r[1]}</a>' for r in rows)
    return page('<h1>Вступительный экзамен</h1><article>'
                '3 вопроса · 5 минут · 10 баллов'
                '<form method="post" action="/start"><p>Номер участника</p>'
                '<input name="student" type="number" min="1" max="999999" '
                'required><button class="on">Начать</button></form></article>'
                '<h2>Продолжить попытку</h2>' + (links or 'Нет черновиков'))


def show_exam(row):
    number = row["id"]
    if row["score"] is not None:
        return page(f'<h1>Попытка № {number} завершена</h1>'
                    f'<article>Участник {row["student"]}'
                    f'<h2>{row["score"]} из 10 баллов</h2></article>')
    answers = json.loads(row["answers"])
    left = max(0, row["deadline"] - int(time.time()))
    body = f'<h2>Попытка № {number} · осталось <span id="t"></span></h2>'
    body += f"""<script>let n={left};function tick(){{
    document.getElementById('t').textContent=Math.floor(n/60)+':'+
    String(n%60).padStart(2,'0');if(n--<=0)location.reload()}}
    tick();setInterval(tick,1000)</script>"""
    for q, (title, options) in QUESTIONS.items():
        body += (f'<article><b>{q}. {title}</b><form method="post" '
                 f'action="/answer?id={number}&q={q}">')
        for key, value in zip("АБВ", options):
            style = "on" if answers.get(q) == key else ""
            body += (f'<button name="choice" value="{key}" class="{style}">'
                     f'{key}. {value}</button>')
        body += '</form></article>'
    return page(body + f'<form method="post" action="/finish?id={number}">'
                '<button class="on">Завершить тест</button></form>')


def results(rows):
    lines = ''.join(f'<tr><td><a href="/exam?id={i}">{i}</a></td>'
                    f'<td>{s}</td><td>{v}</td></tr>' for i, s, v in rows)
    return page('<h1>Результаты</h1><a href="/csv">Скачать CSV</a>'
                '<a href="/analysis">Графики</a>'
                '<article><table><tr><th>Попытка</th><th>Участник</th>'
                '<th>Балл</th></tr>' + lines + '</table>'
                + ('' if lines else 'Результатов пока нет') + '</article>')
