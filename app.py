from pathlib import Path

import pandas as pd
import streamlit as st

from Python.student_data import load_project_csv, prepare_data, public_columns

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "Dataset"

st.set_page_config(page_title="Student Performance Dashboard", page_icon="🎓", layout="wide")


@st.cache_data
def read_csv_bytes(contents: bytes) -> pd.DataFrame:
    from io import BytesIO
    return pd.read_csv(BytesIO(contents))


st.title("🎓 Student Performance and Attendance Dashboard")
st.caption("Explore academic marks, attendance, grades and class results.")
uploaded = st.sidebar.file_uploader("Upload your student CSV dataset (optional)", type=["csv"])
try:
    if uploaded is not None:
        raw = read_csv_bytes(uploaded.getvalue())
        source_name = uploaded.name
    else:
        raw, source_name = load_project_csv(DATA_DIR)
    df, quality = prepare_data(raw)
except Exception as exc:
    st.error(f"Could not load or prepare the dataset: {exc}")
    st.stop()

display_df = public_columns(df)
st.sidebar.markdown("---")
st.sidebar.write(f"**Dataset:** {source_name}")
st.sidebar.write(f"**Records:** {len(df):,}")
st.sidebar.write(f"**Duplicate rows removed:** {quality['duplicate_rows_removed']:,}")

st.subheader("Class Overview")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Students", f"{len(df):,}")
att = df["attendance_percentage"].dropna() if "attendance_percentage" in df else pd.Series(dtype=float)
k2.metric("Average Attendance", f"{att.mean():.1f}%" if not att.empty else "Not available")
marks = df["average_marks"].dropna() if "average_marks" in df else pd.Series(dtype=float)
k3.metric("Average Marks", f"{marks.mean():.1f}" if not marks.empty else "Not available")
k4.metric("Pass Rate", f"{(marks.ge(40).mean() * 100):.1f}%" if not marks.empty else "Not available")

left, right = st.columns(2)
with left:
    st.subheader("Attendance Analysis")
    if not att.empty:
        st.bar_chart(df.set_index("student_id")[["attendance_percentage"]])
        low = df.loc[df["attendance_percentage"] < 75, ["student_id", "attendance_percentage"]].sort_values("attendance_percentage")
        st.caption(f"Attendance is calculated as attended lectures ÷ total lectures. Low-attendance threshold: 75%. ({len(low)} students)")
        st.dataframe(low, width="stretch", hide_index=True)
    else:
        st.info("Attendance needs both total lectures and lectures attended with valid values.")
with right:
    st.subheader("Marks and Grade Distribution")
    if not marks.empty:
        st.bar_chart(df.set_index("student_id")[["average_marks"]])
        if "grade" in df:
            st.bar_chart(df["grade"].value_counts().sort_index())
    else:
        st.info("No usable quiz, midterm or final marks were found.")

left, right = st.columns(2)
with left:
    st.subheader("Top 10 Students")
    if not marks.empty:
        st.dataframe(
            df.loc[df["average_marks"].notna(), ["student_id", "average_marks", "grade", "class_rank"]]
            .sort_values(["average_marks", "student_id"], ascending=[False, True]).head(10),
            width="stretch", hide_index=True,
        )
    else:
        st.info("Top students cannot be ranked because marks are unavailable.")
with right:
    st.subheader("Data Quality")
    st.write(f"Missing marks in at least one assessment: **{quality['rows_with_missing_marks']}**")
    st.write(f"Invalid lecture attendance records: **{quality['invalid_attendance_rows']}**")
    st.write(f"Exact duplicate rows removed: **{quality['duplicate_rows_removed']}**")

st.markdown("---")
st.subheader("Student Records")
st.dataframe(display_df, width="stretch", hide_index=True)
st.download_button(
    "Download cleaned dataset (CSV)", data=display_df.to_csv(index=False).encode("utf-8"),
    file_name="cleaned_student_performance.csv", mime="text/csv",
)
st.info("The bundled demo CSV is synthetic. Use a verified dataset before reporting findings or completing manual grade checks.")
