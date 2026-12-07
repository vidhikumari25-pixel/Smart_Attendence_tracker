import csv
import os
from typing import Dict, Iterator, List, Tuple
from models import Course, InvalidRollNumberError, Student

HEADERS = ["date", "roll_no", "student_name", "course_code", "course_name", "status"]


def init_csv(filename: str = "attendance.csv") -> None:
    if not os.path.exists(filename):
        with open(filename, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=HEADERS)
            writer.writeheader()


def stream_attendance(filename: str = "attendance.csv") -> Iterator[Dict[str, str]]:
    """Generator: ek-ek row yield karta hai."""
    init_csv(filename)
    with open(filename, mode="r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            yield row


def read_attendance(filename: str = "attendance.csv") -> List[Dict[str, str]]:
    return list(stream_attendance(filename))


def save_attendance(
    rec_date: str,
    student: Student,
    course: Course,
    status: str,
    filename: str = "attendance.csv",
) -> None:
    clean_status = status.strip().upper()
    if clean_status not in ("P", "A"):
        raise ValueError("Status should only 'P' or 'A'.")

    init_csv(filename)
    with open(filename, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writerow({
            "date": rec_date.strip(),
            "roll_no": student.roll_no,
            "student_name": student.name,
            "course_code": course.code,
            "course_name": course.name,
            "status": clean_status,
        })


def sort_by_field(records: List[Dict[str, str]], field: str = "date") -> List[Dict[str, str]]:
    """sorting use lambda key."""
    return sorted(records, key=lambda item: item.get(field, ""))


def search_roll_recursive(
    records: List[Dict[str, str]], target_roll: str, idx: int = 0
) -> Tuple[bool, Dict[str, str] | None]:
    """Recursive search by roll number."""
    clean_roll = target_roll.strip().upper()
    if not clean_roll:
        raise InvalidRollNumberError("Enter roll number to search.")
    if idx >= len(records):
        return False, None
    if records[idx]["roll_no"].strip().upper() == clean_roll:
        return True, records[idx]
    return search_roll_recursive(records, clean_roll, idx + 1)
