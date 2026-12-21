import pytest

from src import exam, storage
from src.reports import export_results


def test_saved_attempt(tmp_path):
    path = tmp_path / "test.db"
    db = storage.connect(path)
    number = exam.start(db, 12)
    exam.update(db, number, "1", "Б")
    exam.update(db, number, "1", "А")
    assert not storage.list_completed_results(db)
    db.close()
    db = storage.connect(path)
    assert exam.update(db, number, finish=True)["score"] == 2
    db.close()
    db = storage.connect(path)
    assert exam.update(db, number, finish=True)["score"] == 2
    rows = storage.list_completed_results(db)
    assert [tuple(r) for r in rows] == [(number, 12, 2)]
    assert export_results(rows).splitlines()[1] == "1;12;2"
    db.close()


def test_deadline(monkeypatch):
    db = storage.connect(":memory:")
    monkeypatch.setattr(exam.time, "time", lambda: 10)
    n = exam.start(db, 7)
    exam.update(db, n, "3", "В")
    monkeypatch.setattr(exam.time, "time", lambda: 310)
    assert exam.update(db, n, "1", "А")["score"] == 5
    assert exam.update(db, n, finish=True)["score"] == 5


def test_invalid_data():
    db = storage.connect(":memory:")
    assert export_results([]).splitlines() == ["attempt;student;score"]
    with pytest.raises(ValueError):
        exam.start(db, 0)
    n = exam.start(db, 1)
    with pytest.raises(ValueError):
        exam.update(db, n, "4", "А")
