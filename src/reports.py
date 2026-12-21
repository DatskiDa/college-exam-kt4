import csv
import io


def export_results(rows):
    out = io.StringIO()
    writer = csv.writer(out, delimiter=";")
    writer.writerow(["attempt", "student", "score"])
    writer.writerows(rows)
    return out.getvalue()
