
import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student


HEADER = STUDENT_FIELDS


def ensure_storage(path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(HEADER)


def load_students(path) -> list[dict]:
    ensure_storage(path)

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != list(HEADER):
            raise ValueError("Invalid CSV header")

        students = []

        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError("Invalid CSV row")

            students.append(student_from_dict(row))

    return students


def save_students(path, students) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=HEADER)
        writer.writeheader()

        for student in students:
            validate_student(student)
            writer.writerow(student)


def add_student(path, student: dict) -> None:
    student = student_from_dict(student)
    students = load_students(path)
    students.append(student)
    save_students(path, students)


def list_students(path, sort_by=None) -> list[dict]:
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError("Invalid sort field")

    students = load_students(path)

    if sort_by == "fio":
        students = sorted(students, key=lambda s: s["fio"].casefold())
    elif sort_by == "gpa":
        students = sorted(students, key=lambda s: s["gpa"])

    return students


def find_students(path, substr: str) -> list[dict]:
    students = load_students(path)
    substr = substr.casefold()

    return [
        student for student in students
        if substr in student["fio"].casefold()
    ]


def remove_student(path, fio: str) -> int:
    students = load_students(path)

    remaining = [
        student for student in students
        if student["fio"] != fio
    ]

    removed = len(students) - len(remaining)

    if removed:
        save_students(path, remaining)

    return removed


def update_student(path, fio: str, **fields) -> bool:
    unknown_fields = set(fields) - set(HEADER)

    if unknown_fields:
        raise KeyError(next(iter(unknown_fields)))

    students = load_students(path)

    for i, student in enumerate(students):
        if student["fio"] == fio:
            updated = student.copy()
            updated.update(fields)
            students[i] = student_from_dict(updated)
            save_students(path, students)
            return True

    return False