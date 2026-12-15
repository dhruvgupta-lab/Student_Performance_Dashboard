from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "Dataset"
OUT_DIR = ROOT / "Output"
OUT_DIR.mkdir(exist_ok=True)

# Put your downloaded Kaggle CSV in Dataset and set its name here.
preferred = DATA_DIR / "student_performance.csv"
if preferred.exists():
    input_file = preferred
else:
    candidates = [p for p in DATA_DIR.glob("*.csv") if p.name != "demo_student_performance.csv"]
    input_file = candidates[0] if candidates else DATA_DIR / "demo_student_performance.csv"

df = pd.read_csv(input_file)
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
print(f"Loaded: {input_file.name}")
print("Original shape:", df.shape)
print("Columns:", list(df.columns))

# Remove exact duplicate rows.
df = df.drop_duplicates().copy()

def find_col(*names):
    for name in names:
        if name in df.columns:
            return name
    return None

# Convert known numeric columns safely.
numeric_candidates = [
    "age", "quiz1_marks", "quiz2_marks", "quiz3_marks",
    "total_assignments", "assignments_submitted", "midterm_marks",
    "final_marks", "previous_gpa", "total_lectures", "lectures_attended",
    "total_lab_sessions", "labs_attended", "absences", "gpa"
]
for col in numeric_candidates:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Fill missing numeric values with column median; leave completely empty columns as empty.
for col in df.select_dtypes(include="number").columns:
    if df[col].notna().any():
        df[col] = df[col].fillna(df[col].median())

lecture_total = find_col("total_lectures", "lectures_total")
lecture_attended = find_col("lectures_attended", "attended_lectures")
lab_total = find_col("total_lab_sessions", "total_labs")
lab_attended = find_col("labs_attended", "lab_sessions_attended")

if lecture_total and lecture_attended:
    df["attendance_percentage"] = np.where(
        df[lecture_total] > 0,
        df[lecture_attended] / df[lecture_total] * 100,
        np.nan
    ).round(2)

if lab_total and lab_attended:
    df["lab_attendance_percentage"] = np.where(
        df[lab_total] > 0,
        df[lab_attended] / df[lab_total] * 100,
        np.nan
    ).round(2)

mark_cols = [c for c in ["quiz1_marks", "quiz2_marks", "quiz3_marks", "midterm_marks", "final_marks"] if c in df.columns]
if mark_cols:
    df["average_marks"] = df[mark_cols].mean(axis=1).round(2)
    df["performance_status"] = np.where(df["average_marks"] >= 40, "Pass", "Needs Improvement")

# Add a readable ID only if the source does not provide one.
if "student_id" not in df.columns:
    df.insert(0, "student_id", [f"STU{i:03d}" for i in range(1, len(df)+1)])

# Do not publish personal names or emails in the dashboard.
private_cols = [c for c in ["name", "student_name", "email", "phone", "address"] if c in df.columns]
if private_cols:
    df = df.drop(columns=private_cols)

cleaned_file = OUT_DIR / "cleaned_student_performance.csv"
df.to_csv(cleaned_file, index=False)
df.to_excel(OUT_DIR / "cleaned_student_performance.xlsx", index=False)

summary = {
    "input_file": input_file.name,
    "number_of_students": len(df),
    "number_of_columns": len(df.columns),
    "duplicate_rows_removed": "See console output before/after shape",
}
if "attendance_percentage" in df.columns:
    summary["average_attendance_percentage"] = round(df["attendance_percentage"].mean(), 2)
    summary["students_below_75_attendance"] = int((df["attendance_percentage"] < 75).sum())
if "average_marks" in df.columns:
    summary["class_average_marks"] = round(df["average_marks"].mean(), 2)
    summary["students_needing_improvement"] = int((df["performance_status"] == "Needs Improvement").sum())
pd.Series(summary).to_csv(OUT_DIR / "project_summary.csv", header=["value"])
print("\nSummary:")
for k, v in summary.items():
    print(f"{k}: {v}")

# Charts are generated only when the required columns exist.
sns.set_theme()
if "attendance_percentage" in df.columns:
    plt.figure(figsize=(8, 5))
    sns.histplot(df["attendance_percentage"].dropna(), bins=10, kde=True)
    plt.title("Student Attendance Percentage")
    plt.xlabel("Attendance (%)")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "attendance_distribution.png", dpi=150)
    plt.close()

if "average_marks" in df.columns:
    plt.figure(figsize=(8, 5))
    sns.histplot(df["average_marks"].dropna(), bins=10, kde=True)
    plt.title("Student Average Marks")
    plt.xlabel("Average marks")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "marks_distribution.png", dpi=150)
    plt.close()

print(f"\nDone. Files saved in: {OUT_DIR}")
