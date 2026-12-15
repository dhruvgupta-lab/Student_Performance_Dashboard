# Power BI Dashboard Guide

1. Open Power BI Desktop.
2. Select **Get Data > Text/CSV**.
3. Import `Output/cleaned_student_performance.csv`.
4. Select **Load**.

## Create measures (Modeling > New measure)

```DAX
Total Students = DISTINCTCOUNT(cleaned_student_performance[student_id])

Average Attendance =
AVERAGE(cleaned_student_performance[attendance_percentage])

Average Marks =
AVERAGE(cleaned_student_performance[average_marks])

Low Attendance Students =
CALCULATE(
    DISTINCTCOUNT(cleaned_student_performance[student_id]),
    cleaned_student_performance[attendance_percentage] < 75
)

Pass Students =
CALCULATE(
    DISTINCTCOUNT(cleaned_student_performance[student_id]),
    cleaned_student_performance[performance_status] = "Pass"
)
```

## Suggested visuals
- Cards: Total Students, Average Attendance, Average Marks, Low Attendance Students.
- Clustered column chart: Student ID vs Average Marks (Top 10 filter).
- Bar chart: Student ID vs Attendance Percentage.
- Donut chart: Performance Status and student count.
- Histogram/column chart: Attendance percentage distribution.
- Slicers: Gender and Performance Status (only if those fields exist).

If a field is absent in your actual dataset, skip the visual or adjust the field name.
