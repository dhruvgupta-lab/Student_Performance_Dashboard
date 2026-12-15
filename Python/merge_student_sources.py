"""Merge separate marks and attendance CSV files on student_id (one-to-one)."""
from pathlib import Path

import pandas as pd

from student_data import normalize_columns

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "Dataset"
MARKS_FILE = DATA_DIR / "student_marks.csv"
ATTENDANCE_FILE = DATA_DIR / "student_attendance.csv"
OUTPUT_FILE = DATA_DIR / "student_performance.csv"

if not MARKS_FILE.exists() or not ATTENDANCE_FILE.exists():
    raise SystemExit("Expected Dataset/student_marks.csv and Dataset/student_attendance.csv")

marks = normalize_columns(pd.read_csv(MARKS_FILE))
attendance = normalize_columns(pd.read_csv(ATTENDANCE_FILE))
for label, frame in (("marks", marks), ("attendance", attendance)):
    if "student_id" not in frame:
        raise SystemExit(f"The {label} CSV must contain a student_id column")
    if frame["student_id"].duplicated().any():
        raise SystemExit(f"The {label} CSV has duplicate student_id values; resolve them before merging")

overlap = (set(marks.columns) & set(attendance.columns)) - {"student_id"}
for col in overlap:
    check = marks[["student_id", col]].merge(attendance[["student_id", col]], on="student_id", how="inner", suffixes=("_marks", "_attendance"))
    if not check[f"{col}_marks"].equals(check[f"{col}_attendance"]):
        raise SystemExit(f"Conflicting shared column '{col}' found in marks and attendance files")
attendance = attendance.drop(columns=list(overlap))

merged = marks.merge(attendance, on="student_id", how="outer", validate="one_to_one", indicator=True)
unmatched = int((merged["_merge"] != "both").sum())
merged = merged.drop(columns="_merge")
merged.to_csv(OUTPUT_FILE, index=False)
print(f"Merged {len(merged)} students to {OUTPUT_FILE.name}; unmatched IDs across sources: {unmatched}.")
if unmatched:
    print("Review unmatched IDs in both source files before using results.")
