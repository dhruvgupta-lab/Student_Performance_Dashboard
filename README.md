# Student Performance and Attendance Dashboard

Python, Oracle SQL and Power BI project for descriptive analysis of assessment marks and attendance.

## Data integrity

`Dataset/demo_student_performance.csv` contains 30 synthetic demonstration records. It is not a real Kaggle dataset and must not be presented as collected research. For real analysis, use a properly licensed, verified dataset and place it in `Dataset/student_performance.csv`. If marks and attendance are provided as separate files named `student_marks.csv` and `student_attendance.csv`, merge them first as described below. Keep the dataset's field definitions and grading policy with your report.

Do not publish student names, emails, phone numbers, addresses or other direct identifiers. The dashboard and batch export remove common direct-identifier columns.

## Python workflow

Requires Python 3.10 or later.

```powershell
py -m pip install -r Python/requirements.txt
py Python/analyze_students.py
```

Outputs are written to `Output/`: cleaned CSV and Excel files, project summary, data-quality report, grade hand-check template, and available attendance/marks charts. Missing assessment marks are retained as missing and counted. Attendance outside 0–100% is excluded from attendance KPIs and counted as invalid. Pass rate uses only students with a calculable average mark.

### Merge separate marks and attendance files

Put `student_marks.csv` and `student_attendance.csv` in `Dataset/`. Each must have a unique `student_id`; conflicting repeated fields or duplicate IDs stop the merge for review.

```powershell
py Python/merge_student_sources.py
py Python/analyze_students.py
```

The merge is outer, so unmatched IDs remain visible as rows with missing values. Review the merge count and output quality report before analysis.

## Oracle SQL workflow

In Oracle SQL Developer, run scripts in order: `01_create_tables.sql`, `03_grade_procedure.sql`, `04_views.sql`, then import `Output/cleaned_student_performance.csv` into `STUDENT_PERFORMANCE` using the column headers. Run `02_analysis_queries.sql` for KPIs and cross-tool reconciliation. Review the 20-row grade comparison in `03_grade_procedure.sql` against the Python hand-check template. The DDL matches the bundled demo schema; update the table and import mapping if your chosen real dataset has different fields.

## Power BI workflow

Follow `PowerBI/dashboard_guide.md` to create the report from the cleaned CSV. Save the completed dashboard as `PowerBI/student_performance_dashboard.pbix`. Reconcile its row count, average attendance, average marks, and pass rate against Python and Oracle before reporting results. The guide is not a finished `.pbix` file.

## Required report evidence

Use `Report/project_report_template.md` and `Report/schema.md`. Complete source/license information, KPI definitions, data-quality findings, a manual grade check for 20 students, cross-tool reconciliation and verified insights. A demo video and the finished Power BI `.pbix` must be produced in the corresponding applications; this repository does not contain those artifacts yet.

## Run the Streamlit dashboard

From the project root, use the one-command launcher to install requirements, generate the backend analysis outputs, then start the Streamlit frontend:

```powershell
.\run_project.ps1
```

If PowerShell blocks the script, allow it for the current terminal session and run it again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\run_project.ps1
```

The previous `run_streamlit.ps1` filename remains as a shortcut to the same combined runner.

The app uses `Dataset/student_performance.csv` when present; otherwise it uses another CSV in the folder or the synthetic demo. It also accepts a CSV upload. Check the displayed dataset name before interpreting results.
