# Program 1 - Hive Employee Salary Analysis

## Objective
To perform employee salary analysis using Apache Hive and SQL queries.

## Technologies Used
- Apache Hadoop 3.4.2
- Apache Hive 4.1.0
- Apache Beeline
- HDFS
- MapReduce

## Dataset
The `employees.csv` file contains 10 employee records with:
- Employee ID
- Employee Name
- Department
- Designation
- Salary
- Joining Year

## Operations Performed
1. Created the `employee_salary_db` database.
2. Created the `employees` table in Hive.
3. Loaded employee records from HDFS.
4. Displayed all employee records.
5. Performed department-wise salary analysis.
6. Calculated overall salary statistics.

## Department-wise Analysis

| Department | Employees | Average Salary | Highest Salary | Lowest Salary |
|---|---:|---:|---:|---:|
| Finance | 2 | 48500 | 52000 | 45000 |
| HR | 2 | 55000 | 68000 | 42000 |
| IT | 4 | 59000 | 75000 | 48000 |
| Sales | 2 | 55000 | 70000 | 40000 |

## Overall Statistics
- Total Employees: 10
- Average Salary: 55300
- Highest Salary: 75000
- Lowest Salary: 40000

## Execution Steps

### Step 1: Start Hadoop
Ensure HDFS and YARN services are running.

### Step 2: Start HiveServer2
Open a terminal and run:

```bash
hiveserver2
```

Keep this terminal running.

### Step 3: Upload the CSV file to HDFS
From the repository root, open another terminal and run:

```bash
hdfs dfs -mkdir -p /user/hive/employee_salary/input
hdfs dfs -put -f Module4/Program1_Hive_Employee_Salary/input/employees.csv /user/hive/employee_salary/input/
```

### Step 4: Connect using Beeline

```bash
beeline -u jdbc:hive2://localhost:10000/default
```

### Step 5: Load the dataset
Execute:

```sql
LOAD DATA INPATH '/user/hive/employee_salary/input/employees.csv'
INTO TABLE employee_salary_db.employees;
```

### Step 6: Execute the SQL script
Run from the Beeline prompt:

```sql
!run Module4/Program1_Hive_Employee_Salary/code/employee_salary_analysis.sql
```

The script uses MapReduce execution mode for the analysis queries.

## Output Files
- `output/department_salary_analysis.txt`
- `output/overall_salary_statistics.txt`
- `output/sql_script_execution.txt`

## Execution Status
Successfully executed using Apache Hive 4.1.0 with Hadoop MapReduce. All 10 employee records were processed, and department-wise and overall salary statistics were generated successfully.
