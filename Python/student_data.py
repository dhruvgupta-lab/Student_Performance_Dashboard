"""Shared data loading and preparation for the dashboard and batch pipeline."""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pandas as pd

MARK_COLUMNS = [
    "quiz1_marks", "quiz2_marks", "quiz3_marks", "midterm_marks", "final_marks"
]
NUMERIC_COLUMNS = [
    "age", "total_assignments", "assignments_submitted", "previous_gpa",
    "total_lectures", "lectures_attended", "total_lab_sessions", "labs_attended",
    "absences", "attendance_percentage", "lab_attendance_percentage", *MARK_COLUMNS,
]
PRIVATE_COLUMNS = {
    "name", "student_name", "first_name", "last_name", "email", "phone",
    "address", "date_of_birth", "full_name", "student_full_name", "mobile",
    "mobile_number", "contact_number",
}


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize common CSV headers and map common aliases to project names."""
    result = df.copy()
    result.columns = [re.sub(r"[^a-z0-9]+", "_", str(c).strip().lower()).strip("_") for c in result.columns]
    aliases = {
        "studentid": "student_id", "id": "student_id",
        "lectures_total": "total_lectures", "attended_lectures": "lectures_attended",
        "total_labs": "total_lab_sessions", "lab_sessions_attended": "labs_attended",
        "quiz_1_marks": "quiz1_marks", "quiz_2_marks": "quiz2_marks",
        "quiz_3_marks": "quiz3_marks", "midterm": "midterm_marks",
        "final": "final_marks", "gpa": "previous_gpa",
    }
    for old, new in aliases.items():
        if old in result.columns and new not in result.columns:
            result = result.rename(columns={old: new})
    return result


def grade_for_marks(value):
    if pd.isna(value):
        return pd.NA
    if value >= 90:
        return "A+"
    if value >= 80:
        return "A"
    if value >= 70:
        return "B"
    if value >= 60:
        return "C"
    if value >= 40:
        return "D"
    return "F"


def prepare_data(source: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Clean rows without filling absent marks or invalid attendance with invented values."""
    original_rows = len(source)
    df = normalize_columns(source)
    duplicates = int(df.duplicated().sum())
    df = df.drop_duplicates().copy()

    for col in NUMERIC_COLUMNS:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    lecture_total = "total_lectures" if "total_lectures" in df else None
    lecture_attended = "lectures_attended" if "lectures_attended" in df else None
    if lecture_total and lecture_attended:
        valid = (df[lecture_total] > 0) & (df[lecture_attended] >= 0) & (df[lecture_attended] <= df[lecture_total])
        df["attendance_percentage"] = np.where(valid, df[lecture_attended] / df[lecture_total] * 100, np.nan).round(2)
        invalid_attendance = int((~valid & df[lecture_total].notna() & df[lecture_attended].notna()).sum())
    elif "attendance_percentage" in df.columns:
        valid = df["attendance_percentage"].between(0, 100, inclusive="both")
        invalid_attendance = int((df["attendance_percentage"].notna() & ~valid).sum())
        df.loc[~valid, "attendance_percentage"] = np.nan
    elif "absences" in df.columns:
        invalid_attendance = 0
    else:
        invalid_attendance = 0

    if "total_lab_sessions" in df and "labs_attended" in df:
        lt, la = df["total_lab_sessions"], df["labs_attended"]
        valid_lab = (lt > 0) & (la >= 0) & (la <= lt)
        df["lab_attendance_percentage"] = np.where(valid_lab, la / lt * 100, np.nan).round(2)

    marks = [c for c in MARK_COLUMNS if c in df.columns]
    if marks:
        df["missing_mark_count"] = df[marks].isna().sum(axis=1)
        df["average_marks"] = df[marks].mean(axis=1).round(2)
        df["performance_status"] = np.where(df["average_marks"] >= 40, "Pass", "Needs Improvement")
        df.loc[df["average_marks"].isna(), "performance_status"] = "Not Available"
        df["grade"] = df["average_marks"].map(grade_for_marks).astype("string")
        df["class_rank"] = df["average_marks"].rank(method="min", ascending=False).astype("Int64")
    else:
        df["missing_mark_count"] = pd.NA

    if "student_id" not in df.columns:
        df.insert(0, "student_id", [f"STU{i:03d}" for i in range(1, len(df) + 1)])
    df["student_id"] = df["student_id"].astype("string")

    quality = {
        "input_rows": original_rows,
        "rows_after_deduplication": len(df),
        "duplicate_rows_removed": duplicates,
        "invalid_attendance_rows": invalid_attendance,
        "rows_with_missing_marks": int((df["missing_mark_count"].fillna(0) > 0).sum()),
        "rows_without_calculable_marks": int(df["average_marks"].isna().sum()) if "average_marks" in df else None,
        "students_below_75_attendance": int((df["attendance_percentage"] < 75).sum()) if "attendance_percentage" in df else None,
        "students_in_tied_mark_ranks": int(df.loc[df["average_marks"].notna(), "average_marks"].duplicated(keep=False).sum()) if "average_marks" in df else None,
    }
    return df, quality


def public_columns(df: pd.DataFrame) -> pd.DataFrame:
    return df.drop(columns=[c for c in df.columns if c in PRIVATE_COLUMNS], errors="ignore")


def load_project_csv(data_dir: Path) -> tuple[pd.DataFrame, str]:
    preferred = data_dir / "student_performance.csv"
    if preferred.exists():
        path = preferred
    else:
        if (data_dir / "student_marks.csv").exists() and (data_dir / "student_attendance.csv").exists():
            raise ValueError("Separate marks and attendance files are present. Run Python/merge_student_sources.py first.")
        candidates = sorted(p for p in data_dir.glob("*.csv") if p.name != "demo_student_performance.csv")
        path = candidates[0] if candidates else data_dir / "demo_student_performance.csv"
    return pd.read_csv(path), path.name
