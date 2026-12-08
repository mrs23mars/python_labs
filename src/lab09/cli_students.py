
import argparse
import sys

from src.lab08.models import format_student
from src.lab09.group import (
    add_student,
    list_students,
    find_students,
    remove_student,
    update_student,
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--db",
        default="data/lab09/students.csv",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("--fio", required=True)
    add_parser.add_argument("--birthdate", required=True)
    add_parser.add_argument("--group", required=True)
    add_parser.add_argument("--gpa", required=True, type=float)

    list_parser = subparsers.add_parser("list")
    list_parser.add_argument("--sort", choices=("fio", "gpa"))

    find_parser = subparsers.add_parser("find")
    find_parser.add_argument("--q", required=True)

    remove_parser = subparsers.add_parser("remove")
    remove_parser.add_argument("--fio", required=True)

    update_parser = subparsers.add_parser("update")
    update_parser.add_argument("--fio", required=True)
    update_parser.add_argument("--gpa", type=float)
    update_parser.add_argument("--group")
    update_parser.add_argument("--birthdate")

    args = parser.parse_args()

    try:
        if args.command == "add":
            student = {
                "fio": args.fio,
                "birthdate": args.birthdate,
                "group": args.group,
                "gpa": args.gpa,
            }
            add_student(args.db, student)
            print("Student added")

        elif args.command == "list":
            students = list_students(args.db, args.sort)

            for student in students:
                print(format_student(student))

        elif args.command == "find":
            students = find_students(args.db, args.q)

            for student in students:
                print(format_student(student))

        elif args.command == "remove":
            removed = remove_student(args.db, args.fio)
            print(f"Removed: {removed}")

        elif args.command == "update":
            fields = {
                key: value
                for key, value in {
                    "gpa": args.gpa,
                    "group": args.group,
                    "birthdate": args.birthdate,
                }.items()
                if value is not None
            }

            if not fields:
                raise ValueError("No fields to update")

            updated = update_student(args.db, args.fio, **fields)

            if updated:
                print("Student updated")
            else:
                print("Student not found")

    except (ValueError, KeyError, TypeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
