# Big Data Analytics — Module 1 Case Studies

This module contains two practical case studies covering
data types, databases, and database migration.

## Repository Structure

```text
Module1/
├── README.md
├── INSTALLATION.md
├── Program1_Online_Shopping/
│   ├── input/
│   │   ├── customers.csv
│   │   ├── transactions.json
│   │   └── reviews.txt
│   ├── code/
│   │   └── analyze_ecommerce.py
│   └── output/
│       └── program1_output.txt
└── Program2_Student_DB_Migration/
    ├── input/
    │   ├── students.csv
    │   └── students.json
    ├── code/
    │   ├── mysql_students.sql
    │   └── mongodb_students.js
    └── output/
        ├── mysql_output.txt
        └── mongodb_output.txt
```

## Program 1: Online Shopping Website Data

### Objective
Classify and analyze structured, semi-structured,
and unstructured data.

### Datasets
- customers.csv: Structured data.
- transactions.json: Semi-structured data.
- reviews.txt: Unstructured data.

### Operations
- Read customer records using Python csv module.
- Calculate average age by membership.
- Load transactions using json module.
- Check optional coupon fields.
- Count positive and negative words in reviews.

### Execute
```bash
python3 Program1_Online_Shopping/code/analyze_ecommerce.py
```

Output:
`Program1_Online_Shopping/output/program1_output.txt`

## Program 2: Student Database Migration

### Objective
Compare MySQL relational database storage
with MongoDB document-based storage.

### Operations
- Create a student table in MySQL.
- Insert and retrieve six student records.
- Insert the same six students into MongoDB.
- Query students based on department and CGPA.
- Add a new skills field to one MongoDB document.

### Execute MySQL
```bash
sudo mysql -t < Program2_Student_DB_Migration/code/mysql_students.sql
```

### Execute MongoDB
```bash
mongosh --quiet --file Program2_Student_DB_Migration/code/mongodb_students.js
```

### Key Observation
MySQL uses a predefined table schema.
MongoDB supports flexible documents and optional fields.

## Conclusion

These case studies demonstrate different data formats
and compare relational and NoSQL database operations
using practical examples.
