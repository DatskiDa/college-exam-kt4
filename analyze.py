"""Запуск анализа из корня проекта."""
import argparse
from pathlib import Path

from src.load import clean
from src.report import render


def run(source, target):
    with source.open(encoding="utf-8-sig", newline="") as stream:
        text, html = render(*clean(stream))
    target.mkdir(parents=True, exist_ok=True)
    (target / "report.txt").write_text(text, encoding="utf-8")
    (target / "charts.html").write_text(html, encoding="utf-8")
    return text


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path, nargs="?",
                        default=Path("data/results.csv"))
    try:
        print(run(parser.parse_args().csv, Path("output")))
        print("Готовы output/charts.html и output/report.txt")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Не удалось создать отчёт: {error}\n")
