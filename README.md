# Smart_Attendence_tracker

A command-line Python application to manage student attendance records in CSV, search and sort entries, and generate analytics, defaulter lists (`<75%`), summary reports, and charts.

## Features
- Generate sample attendance data (`120` rows) in `attendance.csv`.
- Add new attendance records (`P`/`A`) with input and roll-number validation.
- Sort records by `date`, `roll_no`, or `course_code`.
- Recursively search records by roll number.
- Compute attendance percentages, mean, median, and standard deviation.
- Identify defaulters with attendance below `75%`, save `insights.txt`, and generate charts in `charts/`.
- Demonstrate OOP classes and Python data structures (`list`, `dict`, `set`, `tuple`).

## Project Structure
- `main.py` — CLI menu (`1–7`), input handling, table formatting, and module coordination.
- `models.py` — `Student`, `AuditStudent`, and `Course` classes plus `InvalidRollNumberError`.
- `storage.py` — CSV read/write, streaming, sorting, and recursive roll-number search.
- `generate_data.py` — Sample attendance dataset generator.
- `analysis.py` — Data cleaning, statistics, defaulter detection, `insights.txt`, and charts.

## How to Run
```bash
pip install pandas numpy matplotlib
python main.py
