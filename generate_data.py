import csv
import random
from datetime import date, timedelta


def create_sample_csv(filename: str = "attendance.csv") -> None:
    random.seed(42)

    students = [
        ("CS101", "Aarav Sharma", 0.90),
        ("CS102", "Diya Verma", 0.85),
        ("CS103", "Rohan Gupta", 0.60),
        ("CS104", "Ananya Singh", 0.88),
        ("CS105", "Kabir Patel", 0.55),
        ("CS106", "Meera Nair", 0.80),
        ("CS107", "Vihaan Joshi", 0.65),
        ("CS108", "Kavya Rao", 0.92),
    ]

    courses = [
        ("PY101", "Python Programming"),
        ("DL102", "Digital Logic"),
        ("MA103", "Linear Algebra"),
    ]

    start = date(2026, 11, 1)
    rows = []

    for d in range(5):
        curr_date = (start + timedelta(days=d)).isoformat()
        for c_code, c_name in courses:
            for r_no, s_name, p_prob in students:
                status = "P" if random.random() < p_prob else "A"
                rows.append([curr_date, r_no, s_name, c_code, c_name, status])

    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "roll_no", "student_name", "course_code", "course_name", "status"])
        writer.writerows(rows)

    print(f"{len(rows)} records saved in '{filename}' .")


if __name__ == "__main__":
    create_sample_csv()