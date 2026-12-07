import os
from typing import Dict, Tuple
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def process_attendance(
    filename: str = "attendance.csv", charts_dir: str = "charts"
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    os.makedirs(charts_dir, exist_ok=True)
    df = pd.read_csv(filename)
    if df.empty:
        raise ValueError("No data in CSV.")

    for col in ["roll_no", "student_name", "course_code", "course_name", "status"]:
        df[col] = df[col].astype(str).str.strip()

    df["roll_no"] = df["roll_no"].str.upper()
    df["course_code"] = df["course_code"].str.upper()
    df["status"] = df["status"].str.upper()

    df = df.dropna(subset=["date", "roll_no", "student_name", "course_code", "status"])
    df = df[df["status"].isin(["P", "A"])]
    df = df.drop_duplicates(subset=["date", "roll_no", "course_code"], keep="last")

    df["present_num"] = np.where(df["status"] == "P", 1, 0)

    summary = (
        df.groupby(["roll_no", "student_name"], as_index=False)
        .agg(total_classes=("present_num", "count"), attended=("present_num", "sum"))
    )
    summary["attendance_pct"] = np.round((summary["attended"] / summary["total_classes"]) * 100, 2)
    summary = summary.sort_values(by="attendance_pct", ascending=False).reset_index(drop=True)
    return df, summary


def create_charts_and_summary(
    df: pd.DataFrame,
    summary: pd.DataFrame,
    charts_dir: str = "charts",
    txt_file: str = "insights.txt",
) -> Dict[str, object]:
    os.makedirs(charts_dir, exist_ok=True)

    defaulters = summary[summary["attendance_pct"] < 75.0].copy()
    pct_vals = summary["attendance_pct"].to_numpy()

    mean_val = float(np.mean(pct_vals))
    median_val = float(np.median(pct_vals))
    std_val = float(np.std(pct_vals))

    course_df = (
        df.groupby("course_code", as_index=False)
        .agg(pct=("present_num", lambda s: round(float(np.mean(s) * 100), 2)))
    )
    daily_df = (
        df.groupby("date", as_index=False)
        .agg(pct=("present_num", lambda s: round(float(np.mean(s) * 100), 2)))
        .sort_values("date")
    )

    # Chart 1: Subject-wise bar chart
    plt.figure(figsize=(7, 4))
    plt.bar(course_df["course_code"], course_df["pct"])
    plt.axhline(75, linestyle="--", label="75% Limit")
    plt.title("Subject-Wise Attendance (%)")
    plt.xlabel("Course")
    plt.ylabel("Attendance (%)")
    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()
    c1 = os.path.join(charts_dir, "subject_bar.png")
    plt.savefig(c1)
    plt.close()

    # Chart 2: Day-wise trend line
    plt.figure(figsize=(7, 4))
    plt.plot(daily_df["date"], daily_df["pct"], marker="o")
    plt.axhline(75, linestyle="--", label="75% Limit")
    plt.title("Day-Wise Attendance Trend")
    plt.xlabel("Date")
    plt.ylabel("Attendance (%)")
    plt.xticks(rotation=25)
    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()
    c2 = os.path.join(charts_dir, "day_trend.png")
    plt.savefig(c2)
    plt.close()

    # Chart 3: Student-wise attendance chart
    plt.figure(figsize=(8, 4))
    plt.bar(summary["roll_no"], summary["attendance_pct"])
    plt.axhline(75, linestyle="--", label="75% Limit")
    plt.title("Student-Wise Attendance (%)")
    plt.xlabel("Roll No")
    plt.ylabel("Attendance (%)")
    plt.xticks(rotation=25)
    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()
    c3 = os.path.join(charts_dir, "student_bar.png")
    plt.savefig(c3)
    plt.close()

    with open(txt_file, mode="w", encoding="utf-8") as f:
        f.write("SMART ATTENDANCE TRACKER - SUMMARY\n")
        f.write("-" * 38 + "\n")
        f.write(f"Total Records: {len(df)}\n")
        f.write(f"Total Students: {len(summary)}\n")
        f.write(f"Mean Attendance: {mean_val:.2f}%\n")
        f.write(f"Median Attendance: {median_val:.2f}%\n")
        f.write(f"Std Deviation: {std_val:.2f}%\n")
        f.write(f"Defaulters (<75%): {len(defaulters)}\n")
        for _, row in defaulters.iterrows():
            f.write(f"  - {row['roll_no']} ({row['student_name']}): {row['attendance_pct']:.2f}%\n")

    return {
        "defaulters": defaulters,
        "mean": mean_val,
        "median": median_val,
        "std": std_val,
        "charts": [c1, c2, c3],
        "summary_file": txt_file,
    }