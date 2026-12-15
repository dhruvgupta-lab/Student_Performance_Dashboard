from pathlib import Path
import pandas as pd
import numpy as np
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "Dataset"
OUTPUT_DIR = ROOT / "Output"
OUTPUT_DIR.mkdir(exist_ok=True)

st.set_page_config(page_title="Student Performance Dashboard", page_icon="🎓", layout="wide")

@st.cache_data
def load_data(uploaded_file):
    if uploaded_file is not None:
        data = pd.read_csv(uploaded_file)
        source = uploaded_file.name
    else:
        preferred = DATA_DIR / "student_performance.csv"
        demo = DATA_DIR / "demo_student_performance.csv"
        candidates = [p for p in DATA_DIR.glob("*.csv") if p.name != "demo_student_performance.csv"]
        path = preferred if preferred.exists() else (candidates[0] if candidates else demo)
        data = pd.read_csv(path)
        source = path.name
    data.columns = [str(c).strip().lower().replace(" ", "_") for c in data.columns]
    return data, source

def find_col(df, *names):
    for name in names:
        if name in df.columns:
            return name
    return None

st.title("🎓 Student Performance and Attendance Dashboard")
st.caption("Explore student marks, attendance patterns and academic performance.")

uploaded = st.sidebar.file_uploader("Upload your student CSV dataset (optional)", type=["csv"])
try:
    raw, source_name = load_data(uploaded)
except Exception as e:
    st.error(f"Could not load the dataset: {e}")
    st.stop()

df = raw.drop_duplicates().copy()
numeric_cols = [
    "age", "quiz1_marks", "quiz2_marks", "quiz3_marks", "total_assignments",
    "assignments_submitted", "midterm_marks", "final_marks", "previous_gpa",
    "total_lectures", "lectures_attended", "total_lab_sessions", "labs_attended",
    "absences", "gpa", "gradeclass"
]
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
for col in df.select_dtypes(include="number").columns:
    if df[col].notna().any():
        df[col] = df[col].fillna(df[col].median())

lecture_total = find_col(df, "total_lectures", "lectures_total")
lecture_attended = find_col(df, "lectures_attended", "attended_lectures")
lab_total = find_col(df, "total_lab_sessions", "total_labs")
lab_attended = find_col(df, "labs_attended", "lab_sessions_attended")

if lecture_total and lecture_attended:
    df["attendance_percentage"] = np.where(
        df[lecture_total] > 0, df[lecture_attended] / df[lecture_total] * 100, np.nan
    ).round(2)
elif "absences" in df.columns:
    # Absences alone cannot produce attendance percentage without total class count.
    df["attendance_percentage"] = np.nan

if lab_total and lab_attended:
    df["lab_attendance_percentage"] = np.where(
        df[lab_total] > 0, df[lab_attended] / df[lab_total] * 100, np.nan
    ).round(2)

marks = [c for c in ["quiz1_marks", "quiz2_marks", "quiz3_marks", "midterm_marks", "final_marks"] if c in df.columns]
if marks:
    df["average_marks"] = df[marks].mean(axis=1).round(2)
    df["performance_status"] = np.where(df["average_marks"] >= 40, "Pass", "Needs Improvement")

id_col = find_col(df, "student_id", "studentid", "id")
if not id_col:
    df.insert(0, "student_id", [f"STU{i:03d}" for i in range(1, len(df)+1)])
    id_col = "student_id"

# Keep personal identifiers out of dashboard display and exports.
private_cols = [c for c in ["name", "student_name", "email", "phone", "address"] if c in df.columns]
display_df = df.drop(columns=private_cols, errors="ignore")

st.sidebar.markdown("---")
st.sidebar.write(f"**Dataset:** {source_name}")
st.sidebar.write(f"**Records:** {len(df)}")

st.subheader("Class Overview")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Students", f"{len(df):,}")
if "attendance_percentage" in df and df["attendance_percentage"].notna().any():
    c2.metric("Average Attendance", f"{df['attendance_percentage'].mean():.1f}%")
else:
    c2.metric("Average Attendance", "Not available")
if "average_marks" in df:
    c3.metric("Average Marks", f"{df['average_marks'].mean():.1f}")
else:
    c3.metric("Average Marks", "Not available")
if "attendance_percentage" in df and df["attendance_percentage"].notna().any():
    c4.metric("Below 75% Attendance", int((df["attendance_percentage"] < 75).sum()))
else:
    c4.metric("Below 75% Attendance", "Not available")

st.markdown("---")
left, right = st.columns(2)
with left:
    st.subheader("Attendance Analysis")
    if "attendance_percentage" in df and df["attendance_percentage"].notna().any():
        st.bar_chart(df.set_index(id_col)["attendance_percentage"], y="attendance_percentage")
        st.caption("Attendance percentage = lectures attended ÷ total lectures × 100.")
    else:
        st.info("Attendance percentage cannot be calculated from the available columns. The dataset needs both total lectures and lectures attended.")
with right:
    st.subheader("Marks Analysis")
    if "average_marks" in df:
        st.bar_chart(df.set_index(id_col)["average_marks"], y="average_marks")
    else:
        st.info("No quiz, midterm or final marks columns were found.")

left2, right2 = st.columns(2)
with left2:
    st.subheader("Performance Status")
    if "performance_status" in df:
        st.bar_chart(df["performance_status"].value_counts())
        st.caption("For this starter dashboard, 40 average marks is used as a provisional pass threshold. Confirm your college's grading rule before submission.")
    else:
        st.info("Performance status is not available.")
with right2:
    st.subheader("Top 10 Students")
    if "average_marks" in df:
        top = df[[id_col, "average_marks"]].sort_values("average_marks", ascending=False).head(10)
        st.dataframe(top, use_container_width=True, hide_index=True)
    else:
        st.info("Top students cannot be ranked because marks columns were not found.")

st.markdown("---")
st.subheader("Student Records")
st.dataframe(display_df, use_container_width=True, hide_index=True)

csv = display_df.to_csv(index=False).encode("utf-8")
st.download_button("Download cleaned dataset (CSV)", data=csv, file_name="cleaned_student_performance.csv", mime="text/csv")

st.info("Note: If the dashboard is using demo_student_performance.csv, its values are synthetic sample data. Upload or add your real Kaggle CSV before using results in your project report.")
