# Program 2 – Student Performance Analysis

## 1. Overview

This program demonstrates MongoDB data analysis using a Student Performance Management System. It stores student records and performs queries, sorting, ranking, and aggregation operations.

## 2. Technologies Used

- MongoDB Community Server 9.0.8
- MongoDB Shell (mongosh) 2.14.3
- JavaScript

## 3. Database Details

- Database: `student_performance_db`
- Collection: `Students`

## 4. Operations Performed

1. Insert six student records.
2. Display all student records.
3. Find students who scored more than 80 marks.
4. Sort students by marks in descending order.
5. Display student rankings.
6. Calculate overall average, highest, and lowest marks.
7. Calculate department-wise average marks using aggregation.

## 5. Project Structure

```text
Program2_Student_Performance/
├── input/
│   └── students.json
├── code/
│   └── student_performance.js
└── output/
    └── program2_output.txt
```

## 6. Execution

From the repository root, run:

```bash
mongosh --quiet --file Module3/Program2_Student_Performance/code/student_performance.js
```

To save the output:

```bash
mongosh --quiet --file Module3/Program2_Student_Performance/code/student_performance.js | tee Module3/Program2_Student_Performance/output/program2_output.txt
```

## 7. Expected Result

- Six student records are inserted.
- Students scoring above 80 are displayed.
- Student rankings are generated in descending order.
- Overall average marks: 84.
- Highest marks: 95.
- Lowest marks: 68.
- Department-wise average marks are calculated.

## 8. Conclusion

This program demonstrates MongoDB queries, sorting, ranking, and aggregation pipelines for analyzing student performance data.
