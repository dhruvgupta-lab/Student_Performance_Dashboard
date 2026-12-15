-- Oracle table aligned with the project's cleaned CSV for the bundled demo schema.
-- If the chosen real dataset has different columns, update this DDL and the CSV
-- export mapping together before importing it.
CREATE TABLE STUDENT_PERFORMANCE (
    STUDENT_ID VARCHAR2(40) PRIMARY KEY,
    AGE NUMBER(3),
    GENDER VARCHAR2(30),
    QUIZ1_MARKS NUMBER(6,2),
    QUIZ2_MARKS NUMBER(6,2),
    QUIZ3_MARKS NUMBER(6,2),
    TOTAL_ASSIGNMENTS NUMBER(6),
    ASSIGNMENTS_SUBMITTED NUMBER(6),
    MIDTERM_MARKS NUMBER(6,2),
    FINAL_MARKS NUMBER(6,2),
    PREVIOUS_GPA NUMBER(5,2),
    TOTAL_LECTURES NUMBER(6),
    LECTURES_ATTENDED NUMBER(6),
    TOTAL_LAB_SESSIONS NUMBER(6),
    LABS_ATTENDED NUMBER(6),
    ATTENDANCE_PERCENTAGE NUMBER(6,2),
    LAB_ATTENDANCE_PERCENTAGE NUMBER(6,2),
    MISSING_MARK_COUNT NUMBER(3),
    AVERAGE_MARKS NUMBER(6,2),
    PERFORMANCE_STATUS VARCHAR2(30),
    GRADE VARCHAR2(2),
    CLASS_RANK NUMBER(6)
);

-- In SQL Developer, import Output/cleaned_student_performance.csv and map
-- columns by header. Missing optional source columns may be left null.
