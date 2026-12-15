-- Optional PL/SQL procedure: grade bands based on average marks.
CREATE OR REPLACE PROCEDURE SHOW_GRADE(p_marks IN NUMBER) AS
    v_grade VARCHAR2(2);
BEGIN
    IF p_marks >= 90 THEN v_grade := 'A+';
    ELSIF p_marks >= 80 THEN v_grade := 'A';
    ELSIF p_marks >= 70 THEN v_grade := 'B';
    ELSIF p_marks >= 60 THEN v_grade := 'C';
    ELSIF p_marks >= 40 THEN v_grade := 'D';
    ELSE v_grade := 'F';
    END IF;
    DBMS_OUTPUT.PUT_LINE('Grade: ' || v_grade);
END;
/

-- Example:
SET SERVEROUTPUT ON;
EXEC SHOW_GRADE(82);
