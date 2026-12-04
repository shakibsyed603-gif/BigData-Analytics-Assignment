SET hive.execution.engine=mr;
CREATE DATABASE IF NOT EXISTS employee_salary_db;

USE employee_salary_db;

CREATE TABLE IF NOT EXISTS employees (
    emp_id INT,
    emp_name STRING,
    department STRING,
    designation STRING,
    salary DOUBLE,
    joining_year INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE;

-- Display all employees
SELECT * FROM employees;

-- Department-wise salary analysis
SELECT
    department,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary), 2) AS average_salary,
    MAX(salary) AS highest_salary,
    MIN(salary) AS lowest_salary
FROM employees
GROUP BY department
ORDER BY department;

-- Overall salary statistics
SELECT
    COUNT(*) AS total_employees,
    ROUND(AVG(salary), 2) AS average_salary,
    MAX(salary) AS highest_salary,
    MIN(salary) AS lowest_salary
FROM employees;
