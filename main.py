from analysis import create_charts_and_summary, process_attendance
from generate_data import create_sample_csv
from models import AuditStudent, Course, InvalidRollNumberError, Student
from storage import read_attendance, save_attendance, search_roll_recursive, sort_by_field


def make_student_history(records: list[dict[str, str]]) -> dict[str, list[str]]:
    rolls = sorted({r["roll_no"] for r in records if r.get("roll_no")})
    return {
        roll: [r["status"] for r in records if r["roll_no"] == roll]
        for roll in rolls
    }


def add_entry() -> None:
    try:
        d = input("Date (YYYY-MM-DD): ").strip()
        roll = input("Roll No: ").strip()
        name = input("Student Name: ").strip()
        student = Student(roll, name)

        c_code = input("Course Code: ").strip()
        c_name = input("Course Name: ").strip()
        course = Course(c_code, c_name)

        status = input("Status (P/A): ").strip().upper()
        save_attendance(d, student, course, status)
        print("Record add ho gaya.")
    except (InvalidRollNumberError, ValueError) as err:
        print(f"Error: {err}")


def show_sorted() -> None:
    records = read_attendance()
    if not records:
        print("No record found.")
        return
    field = input("Sort by (date / roll_no / course_code): ").strip().lower()
    if field not in ("date", "roll_no", "course_code"):
        field = "date"

    for row in sort_by_field(records, field)[:15]:
        print(f"{row['date']} | {row['roll_no']} | {row['student_name']} | {row['course_code']} | {row['status']}")


def search_entry() -> None:
    records = read_attendance()
    roll = input("Search Roll No.: ").strip()
    try:
        found, row = search_roll_recursive(records, roll)
        if found and row:
            print(f"Found: {row['roll_no']} - {row['student_name']} ({row['date']}, {row['status']})")
        else:
            print("Not found.")
    except InvalidRollNumberError as err:
        print(f"Error: {err}")

def print_grid_table(headers: list[str], rows: list[list[object]]) -> None:
    str_rows = [[str(cell) for cell in row] for row in rows]
    widths = [len(h) for h in headers]
    for r in str_rows:
        for i, val in enumerate(r):
            if len(val) > widths[i]:
                widths[i] = len(val)

    border = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    header_line = "| " + " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers)) + " |"

    print(border)
    print(header_line)
    print(border)
    for r in str_rows:
        print("| " + " | ".join(r[i].ljust(widths[i]) for i, _ in enumerate(headers)) + " |")
    print(border)        


def run_report() -> None:
    try:
        df, summary = process_attendance()
        res = create_charts_and_summary(df, summary)

        print("\n--- Student Attendance ---")
        summary_rows = summary[["roll_no", "student_name", "total_classes", "attended", "attendance_pct"]].values.tolist()
        print_grid_table(["Roll No", "Name", "Total", "Present", "Pct (%)"], summary_rows)

        print(f"\nMean: {res['mean']:.2f}% | Median: {res['median']:.2f}% | Std: {res['std']:.2f}%")
        print("\n--- Defaulters (<75%) ---")
        if res["defaulters"].empty:
            print("Koi defaulter nahi hai.")
        else:
            def_rows = res["defaulters"][["roll_no", "student_name", "attendance_pct"]].values.tolist()
            print_grid_table(["Roll No", "Name", "Pct (%)"], def_rows)

        print(f"\nCharts: {res['charts']}")
        print(f"Summary file: {res['summary_file']}")
    except Exception as err:
        print(f"Report Error: {err}")


def check_structures() -> None:
    s_reg = Student("CS101", "Aarav Sharma")
    s_aud = AuditStudent("CS201", "Neha Verma", "Audit")
    c_obj = Course("PY101", "Python Programming")
    fixed_pair = (s_reg.roll_no, c_obj.code)  # tuple

    records = read_attendance()
    history_map = make_student_history(records)  # dict of lists
    unique_present_rolls = {r["roll_no"] for r in records if r["status"] == "P"}  # set

    print(s_reg.info())
    print(s_aud.info())
    print(f"Course: {c_obj} | Tuple: {fixed_pair}")
    print(f"Unique Present Students (set): {len(unique_present_rolls)}")
    if "CS101" in history_map:
        print(f"CS101 history: {history_map['CS101']}")


def main() -> None:
    while True:
        print("\n1. Generate Sample Data (120 rows)")
        print("2. Mark Attendance")
        print("3. View Sorted Records")
        print("4. Search Roll No (Recursive)")
        print("5. Analytics, Defaulters & Charts")
        print("6. OOP & Data Structures Demo")
        print("7. Exit")

        choice = input("Choice (1-7): ").strip()
        if not choice.isdigit():
            print("Enter number between 1 to 7.")
            continue

        opt = int(choice)
        if opt == 1:
            create_sample_csv()
        elif opt == 2:
            add_entry()
        elif opt == 3:
            show_sorted()
        elif opt == 4:
            search_entry()
        elif opt == 5:
            run_report()
        elif opt == 6:
            check_structures()
        elif opt == 7:
            print("Bye!")
            break
        else:
            print("wrong choice.")


if __name__ == "__main__":
    main()