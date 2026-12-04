# Program 1 – Library Management System

## 1. Overview

This program demonstrates basic MongoDB CRUD operations using a Library Management System. It manages book records in a MongoDB collection.

## 2. Technologies Used

- MongoDB Community Server 9.0.8
- MongoDB Shell (mongosh) 2.14.3
- JavaScript

## 3. Database Details

- Database: `library_db`
- Collection: `Books`

## 4. Operations Performed

1. Connect to the MongoDB database.
2. Insert five sample book records.
3. Display all books.
4. Find books that are available.
5. Update the price of Python Programming from 550 to 500.
6. Delete the Big Data Analytics book.
7. Display the final collection.

## 5. Project Structure

```text
Program1_Library_Management/
├── input/
│   └── books.json
├── code/
│   └── library_management.js
└── output/
    └── program1_output.txt
```

## 6. Execution

From the repository root, run:

```bash
mongosh --quiet --file Module3/Program1_Library_Management/code/library_management.js
```

To save the output:

```bash
mongosh --quiet --file Module3/Program1_Library_Management/code/library_management.js | tee Module3/Program1_Library_Management/output/program1_output.txt
```

## 7. Expected Result

- Five books are inserted.
- Available books are displayed.
- The Python Programming book price is updated to 500.
- Big Data Analytics is deleted.
- Four books remain in the final collection.

## 8. Conclusion

This program demonstrates MongoDB document insertion, retrieval, updating, and deletion using a practical Library Management System.
