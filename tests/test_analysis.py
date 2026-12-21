from io import StringIO
from pathlib import Path

import pytest

from analyze import run
from src.analyze import stats
from src.load import clean
from src.reports import export_results


def test_cleanup():
    rows = [(1, 1, ""), (1, 1, 0), (1, 1, 7), (2, 2, 11), (3, 3, -1)]
    assert clean(StringIO(export_results(rows))) == ({1: 0}, 4)


def test_bad_header():
    with pytest.raises(ValueError):
        clean(StringIO("a;b;c"))


def test_empty():
    with pytest.raises(ValueError):
        stats({})


def test_sample(tmp_path):
    sample = Path(__file__).parents[1] / "data/results.csv"
    with sample.open(encoding="utf-8-sig") as stream:
        scores, skipped = clean(stream)
    assert skipped == 2
    assert stats(scores) == (8, 6, 0, 10)
    text = run(sample, tmp_path)
    assert "5 из 8" in text
    assert (tmp_path / "report.txt").read_text(encoding="utf-8") == text
    html = (tmp_path / "charts.html").read_text(encoding="utf-8")
    assert html.count("<article>") == 2
