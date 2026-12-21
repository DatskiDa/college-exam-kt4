"""Учебное приложение для одного локального компьютера."""
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qsl, urlsplit

from src import exam, interface, reports, storage, report


class Handler(BaseHTTPRequestHandler):
    def send(self, body, status=200, csv=False):
        data = body.encode("utf-8")
        self.send_response(status)
        if csv:
            self.send_header("Content-Disposition", "attachment; "
                             "filename=results.csv")
        kind = "text/csv" if csv else "text/html"
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def route(self):
        db = self.server.db
        exam.expire(db)
        url = urlsplit(self.path)
        args = dict(parse_qsl(url.query))
        if self.command == "POST":
            length = int(self.headers.get("Content-Length", 0))
            if not 0 <= length <= 256:
                raise ValueError
            form = dict(parse_qsl(self.rfile.read(length).decode()))
            if url.path == "/start":
                number = exam.start(db, int(form["student"]))
            elif url.path in ("/answer", "/finish"):
                number = int(args["id"])
                if url.path == "/answer":
                    exam.update(db, number, args["q"], form["choice"])
                else:
                    exam.update(db, number, finish=True)
            else:
                raise ValueError
            self.send_response(303)
            self.send_header("Location", f"/exam?id={number}")
            self.end_headers()
        elif url.path == "/":
            rows = db.execute("SELECT id, student FROM attempts "
                              "WHERE score IS NULL")
            self.send(interface.home(rows))
        elif url.path == "/exam":
            row = exam.update(db, int(args["id"]))
            self.send(interface.show_exam(row))
        elif url.path == "/analysis":
            rows = storage.list_completed_results(db)
            if rows:
                scores = {i: v for i, _, v in rows}
                self.send(report.render(scores, 0)[1])
            else:
                self.send(interface.results([]))
        elif url.path in ("/results", "/csv"):
            rows = storage.list_completed_results(db)
            if url.path == "/csv":
                self.send(reports.export_results(rows), csv=True)
            else:
                self.send(interface.results(rows))
        else:
            self.send(interface.page("Страница не найдена"), 404)

    def do_GET(self):
        try:
            self.route()
        except (ValueError, KeyError, sqlite3.Error):
            self.send(interface.page("Не удалось открыть или сохранить "
                                     "попытку. Проверьте номер и ответ."), 400)

    do_POST = do_GET


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 8765), Handler) as server:
        server.db = storage.connect()
        print("Откройте http://127.0.0.1:8765")
        server.serve_forever()
