# Student Performance and Attendance Dashboard

## Problem statement
Describe the need to summarize assessment results and attendance so instructors can identify students who may need support. This analysis is descriptive and does not predict dropout.

## Objectives
- Combine marks and attendance records by student ID when the source data is split.
- Report class results, grades, rank, pass rate and low attendance.
- Validate data quality and reconcile calculations across Python, Oracle and Power BI.

## Dataset and ethics
- Dataset name and publisher/URL: [complete]
- Download/access date and license: [complete]
- Course and term covered: [complete]
- Number of source and cleaned records: [complete]
- Confirm whether the data is synthetic or real. The bundled demo CSV is synthetic and must not be described as collected research data.
- Confirm no direct personal identifiers are published.

## KPI definitions
- **Average marks:** arithmetic mean of available quiz, midterm and final mark fields for each student, then class mean over students with a calculable result. Record missing mark counts; do not fill absent marks with zero or a median.
- **Grade:** A+ >= 90; A >= 80; B >= 70; C >= 60; D >= 40; F < 40. Confirm the institution's grading scale before final submission.
- **Pass rate:** students with average marks >= 40 divided by students with calculable average marks.
- **Attendance percentage:** lectures attended / total lectures * 100. Values outside 0–100 or with zero/missing total are invalid and excluded.
- **Low attendance:** valid attendance below the stated 75% threshold; replace the threshold if the institution requires another value.
- **Rank:** descending average marks using competition ranking; ties receive the same rank.

## Data model
See [schema.md](schema.md). Explain any dataset-specific changes and the row grain.

## Data preparation and quality
Describe ID normalization, join checks, duplicate removal, missing marks, invalid attendance and exclusions. Attach the generated `Output/data_quality_report.csv` after running the pipeline.

## Validation
- Reconcile row counts and KPIs across Python output, Oracle queries and Power BI.
- Manually calculate and record grade checks for 20 students in `Output/grade_handcheck_template.csv`; record reviewer and discrepancies.
- Review absent marks, attendance below threshold and tied ranks. Document outcome and corrections.

## Findings
Use only verified values from `Output/project_summary.csv` and report chart-supported patterns. Separate demo results from findings on real data.

## Limitations and conclusion
Discuss source coverage, missing fields, sample size, grading assumptions and any unmatched IDs. State the practical finding supported by the data without making causal or dropout-prediction claims.

## Submission checklist
- [ ] Python cleaning and merge scripts
- [ ] Oracle DDL, grade function/procedure, views and queries
- [ ] Completed Power BI `.pbix` with slicers and drill-through
- [ ] Data-quality report, completed 20-student grade check and findings
- [ ] Final report and demo video
