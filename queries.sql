-- 1. Average marks per subject
SELECT subject, AVG(marks) AS avg_marks
FROM student_marks
GROUP BY subject;

-- 2. Top students by total marks
SELECT name, SUM(marks) AS total_marks
FROM student_marks
GROUP BY name
ORDER BY total_marks DESC;

-- 3. Students who failed in any subject
SELECT DISTINCT name
FROM student_marks
WHERE marks < 40;

-- 4. Rank students within each subject
SELECT name, subject, marks,
       RANK() OVER (PARTITION BY subject ORDER BY marks DESC) AS subject_rank
FROM student_marks;
