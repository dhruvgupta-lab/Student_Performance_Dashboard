# Power BI Dashboard Build Guide

Import `Output/cleaned_student_performance.csv` after running `Python/analyze_students.py`. The bundled demo has 30 synthetic rows. Use the exact same output file for the reconciliation queries in Oracle.

## Measures

Create these measures using the imported table name (shown below as `cleaned_student_performance`):

```DAX
Total Students = DISTINCTCOUNT(cleaned_student_performance[student_id])

Students With Marks =
CALCULATE(DISTINCTCOUNT(cleaned_student_performance[student_id]),
    NOT ISBLANK(cleaned_student_performance[average_marks]))

Average Attendance = AVERAGE(cleaned_student_performance[attendance_percentage])

Average Marks = AVERAGE(cleaned_student_performance[average_marks])

Pass Rate =
DIVIDE(
    CALCULATE(DISTINCTCOUNT(cleaned_student_performance[student_id]),
        cleaned_student_performance[average_marks] >= 40),
    [Students With Marks]
)

Low Attendance Students =
CALCULATE(DISTINCTCOUNT(cleaned_student_performance[student_id]),
    cleaned_student_performance[attendance_percentage] < 75)
```

Format Pass Rate and Average Attendance as percentages.

## Required report pages and interactions

- **Class Overview:** cards for Total Students, Students With Marks, Average Attendance, Average Marks, Pass Rate, and Low Attendance Students.
- **Class Results:** grade distribution column chart, performance status chart, and a student table with average marks, grade, and class rank.
- **Attendance:** attendance distribution and a table filtered below 75%.
- Add slicers for Gender and Grade (when those columns exist) and an assessment or student slicer suitable to the selected dataset.
- Enable drill-through from the class results page to a student details page using `student_id`; include marks, grade, class rank, attendance, and missing-mark count. Do not include names, emails, or other direct identifiers.
- For Top 10, filter the student table by `average_marks` descending and set a visual-level Top N filter of 10. If displaying rank ties, label that visual “Top 10 ranks” because it can contain more than 10 students.

## Reconciliation before submission

Compare the imported row count, average marks, average attendance, and pass rate to `Output/project_summary.csv` and the matching Oracle results. Investigate differences before reporting. The pass-rate denominator is students with a calculable average mark; missing marks are not treated as zero. Attendance percentages outside 0–100 are set to blank and listed in the data-quality report.

Save the finished report as `PowerBI/student_performance_dashboard.pbix`. The guide is not itself a `.pbix` dashboard.
