# Data Model

The current project analyzes one record per student. If marks and attendance are supplied separately, `Python/merge_student_sources.py` combines them on the unique `student_id` key and produces the analysis file.

```mermaid
erDiagram
    STUDENT_PERFORMANCE {
        string student_id PK
        int age
        string gender
        decimal quiz1_marks
        decimal quiz2_marks
        decimal quiz3_marks
        decimal midterm_marks
        decimal final_marks
        int total_lectures
        int lectures_attended
        int total_lab_sessions
        int labs_attended
        decimal attendance_percentage
        decimal average_marks
        string performance_status
        string grade
        int class_rank
    }
```

The record-level grain is one student for the selected course/term. The demo does not contain a course or term field. Do not combine multiple terms without adding those keys to the model and its primary key.
