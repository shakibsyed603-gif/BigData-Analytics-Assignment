CREATE DATABASE IF NOT EXISTS college_db;
USE college_db;

DROP TABLE IF EXISTS students;

CREATE TABLE students (
    student_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(50),
    semester INT,
    cgpa DECIMAL(3,2),
    email VARCHAR(100)
);

INSERT INTO students
(student_id, name, department, semester, cgpa, email)
VALUES
(101, 'Aarav Sharma', 'CSE', 5, 8.75, 'aarav@college.edu'),
(102, 'Priya Nair', 'ISE', 5, 9.10, 'priya@college.edu'),
(103, 'Rohan Verma', 'ECE', 3, 7.85, 'rohan@college.edu'),
(104, 'Sneha Reddy', 'CSE', 7, 8.95, 'sneha@college.edu'),
(105, 'Karthik Rao', 'AIML', 5, 8.40, 'karthik@college.edu'),
(106, 'Meera Iyer', 'CSE', 3, 9.25, 'meera@college.edu');

SELECT 'ALL STUDENTS' AS Result;
SELECT * FROM students ORDER BY student_id;

SELECT 'CSE STUDENTS WITH CGPA ABOVE 8.5' AS Result;
SELECT name, cgpa
FROM students
WHERE department = 'CSE' AND cgpa > 8.5;

SELECT COUNT(*) AS Total_Students FROM students;
