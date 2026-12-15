"""Prepare the selected student CSV and write reproducible project outputs."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from student_data import load_project_csv, prepare_data, public_columns

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "Dataset"
OUT_DIR = ROOT / "Output"
OUT_DIR.mkdir(exist_ok=True)

raw, input_name = load_project_csv(DATA_DIR)
df, quality = prepare_data(raw)
export_df = public_columns(df)

export_df.to_csv(OUT_DIR / "cleaned_student_performance.csv", index=False)
export_df.to_excel(OUT_DIR / "cleaned_student_performance.xlsx", index=False)

quality_rows = [{"check": key, "value": value} for key, value in quality.items()]
quality_rows.extend(
    {"check": f"missing_values:{col}", "value": int(count)}
    for col, count in df.isna().sum().items()
)
pd.DataFrame(quality_rows).to_csv(OUT_DIR / "data_quality_report.csv", index=False)

summary = {
    "input_file": input_name,
    "input_rows": quality["input_rows"],
    "number_of_students_after_deduplication": len(df),
    "duplicate_rows_removed": quality["duplicate_rows_removed"],
    "rows_with_missing_marks": quality["rows_with_missing_marks"],
    "invalid_attendance_rows": quality["invalid_attendance_rows"],
    "students_in_tied_mark_ranks": quality["students_in_tied_mark_ranks"],
}
if "attendance_percentage" in df:
    summary["average_attendance_percentage"] = round(df["attendance_percentage"].mean(), 2)
    summary["students_below_75_attendance"] = quality["students_below_75_attendance"]
if "average_marks" in df:
    eligible = df["average_marks"].notna()
    summary["students_with_marks"] = int(eligible.sum())
    summary["class_average_marks"] = round(df.loc[eligible, "average_marks"].mean(), 2) if eligible.any() else None
    summary["pass_rate_percentage"] = round((df.loc[eligible, "average_marks"] >= 40).mean() * 100, 2) if eligible.any() else None
    summary["students_needing_improvement"] = int((df["performance_status"] == "Needs Improvement").sum())
pd.Series(summary, name="value").to_csv(OUT_DIR / "project_summary.csv", header=True)

handcheck_cols = [c for c in ["student_id", "average_marks", "grade"] if c in df]
handcheck = df[handcheck_cols].head(20).rename(columns={"grade": "calculated_grade"})
handcheck["manually_verified_grade"] = ""
handcheck["verified_by_reviewer"] = ""
handcheck.to_csv(OUT_DIR / "grade_handcheck_template.csv", index=False)

sns.set_theme()
for col, title, filename, xlabel in [
    ("attendance_percentage", "Student Attendance Percentage", "attendance_distribution.png", "Attendance (%)"),
    ("average_marks", "Student Average Marks", "marks_distribution.png", "Average marks"),
]:
    if col in df and df[col].notna().any():
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.histplot(df[col].dropna(), bins=10, kde=True, ax=ax)
        ax.set(title=title, xlabel=xlabel)
        fig.tight_layout()
        fig.savefig(OUT_DIR / filename, dpi=150)
        plt.close(fig)

print(f"Loaded {input_name}: {quality['input_rows']} input rows, {len(df)} after removing duplicates.")
print(f"Outputs saved in {OUT_DIR}")
print(f"Data quality: {OUT_DIR / 'data_quality_report.csv'}")
