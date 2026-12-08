
from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa) -> dict:
    rec = {
        "fio": fio,
        "birthdate": birthdate,
        "group": group,
        "gpa": gpa,
    }

    validate_student(rec)

    return {
        "fio": " ".join(fio.split()),
        "birthdate": birthdate,
        "group": group.strip(),
        "gpa": float(gpa),
    }


def validate_student(rec: dict) -> None:
    if not isinstance(rec, dict):
        raise ValueError("Student must be a dictionary")

    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError("Invalid student fields")

    for field in ("fio", "group"):
        if not isinstance(rec[field], str) or not rec[field].strip():
            raise ValueError(f"{field} must be a non-empty string")

    if not isinstance(rec["birthdate"], str):
        raise ValueError("birthdate must be a string")

    try:
        birthdate = date.fromisoformat(rec["birthdate"])
    except ValueError:
        raise ValueError("Invalid birthdate format") from None

    if birthdate.isoformat() != rec["birthdate"]:
        raise ValueError("birthdate must have YYYY-MM-DD format")

    if birthdate > date.today():
        raise ValueError("birthdate cannot be in the future")

    gpa = rec["gpa"]

    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa must be a number")

    if not 0 <= gpa <= 5:
        raise ValueError("gpa must be between 0 and 5")


def student_age(rec: dict, today=None) -> int:
    validate_student(rec)

    birthdate = date.fromisoformat(rec["birthdate"])

    if today is None:
        today = date.today()

    age = today.year - birthdate.year

    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age -= 1

    return age


def format_student(rec: dict) -> str:
    validate_student(rec)

    fio = rec["fio"].split()
    initials = "".join(part[0] + "." for part in fio[1:])
    age = student_age(rec)

    return (
        f"{fio[0]} {initials} ({rec['group']}), "
        f"{age} лет, GPA {rec['gpa']:.2f}"
    )


def student_to_dict(rec: dict) -> dict:
    validate_student(rec)
    return rec.copy()


def student_from_dict(d: dict) -> dict:
    if not isinstance(d, dict):
        raise ValueError("Student must be a dictionary")

    try:
        rec = {field: d[field] for field in STUDENT_FIELDS}
    except KeyError as error:
        raise ValueError(f"Missing field: {error.args[0]}") from None

    if isinstance(rec["gpa"], bool):
        raise ValueError("gpa must be a number")

    try:
        rec["gpa"] = float(rec["gpa"])
    except (ValueError, TypeError):
        raise ValueError("Invalid gpa value") from None

    return make_student(**rec)