"""Read a grade CSV, validate rows, and print a course summary."""
import csv
from collections import defaultdict
from pathlib import Path


def load_grades(path: Path) -> list[dict[str, str]]:
    try:
        with path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            required = {"student", "course", "score"}
            if not required.issubset(reader.fieldnames or []):
                raise ValueError("CSV needs student, course, and score columns")
            return list(reader)
    except OSError as exc:
        raise RuntimeError(f"cannot read {path}") from exc


def summarize(rows: list[dict[str, str]]) -> dict[str, dict[str, float]]:
    scores: dict[str, list[float]] = defaultdict(list)
    for line_number, row in enumerate(rows, start=2):
        try:
            student = row["student"].strip()
            course = row["course"].strip()
            score = float(row["score"])
        except (KeyError, ValueError) as exc:
            raise ValueError(f"invalid data on CSV line {line_number}") from exc
        if not student or not course or not 0 <= score <= 100:
            raise ValueError(f"out-of-range or missing value on line {line_number}")
        scores[course].append(score)
    return {
        course: {
            "count": len(values),
            "average": sum(values) / len(values),
            "highest": max(values),
        }
        for course, values in sorted(scores.items())
    }


def main() -> None:
    sample = [
        {"student": "Ari", "course": "Python", "score": "88"},
        {"student": "Mina", "course": "Python", "score": "94"},
        {"student": "Jo", "course": "SQL", "score": "81"},
    ]
    for course, report in summarize(sample).items():
        print(f"{course}: {report['count']} learners, average {report['average']:.1f}")


if __name__ == "__main__":
    main()
