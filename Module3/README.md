# Module 3 – Advanced MongoDB

## Overview

This module demonstrates advanced MongoDB concepts through practical programs and projects. It covers CRUD operations, queries, sorting, aggregation pipelines, indexing, IoT telemetry processing, and ACID transactions.

## Technologies Used

- MongoDB Community Server 9.0.8
- MongoDB Shell (mongosh) 2.14.3
- Python 3.14
- PyMongo 4.20.2
- JavaScript

## Module Contents

| No. | Program / Project | Concepts Covered |
|---|---|---|
| 1 | Library Management | CRUD operations |
| 2 | Student Performance | Queries, sorting, ranking, aggregation |
| 3 | E-commerce Catalog | Flexible schema, compound and wildcard indexes, aggregation |
| 4 | IoT Telemetry | Hourly bucketing, indexing, aggregation, temperature alerts |
| 5 | ACID Asset Ledger | Replica sets, multi-document transactions, rollback, audit logging |

## Folder Structure

```text
Module3/
├── Program1_Library_Management/
├── Program2_Student_Performance/
├── Project1_Ecommerce_Catalog/
├── Project2_IoT_Telemetry/
├── Project3_ACID_Asset_Ledger/
├── INSTALLATION.md
└── README.md
```

Each program/project contains its own README, code, input data where applicable, and saved execution output.

## Execution

The MongoDB JavaScript programs can be executed from the repository root using:

```bash
mongosh --quiet --file Module3/Program1_Library_Management/code/library_management.js
mongosh --quiet --file Module3/Program2_Student_Performance/code/student_performance.js
mongosh --quiet --file Module3/Project1_Ecommerce_Catalog/code/ecommerce_catalog.js
mongosh --quiet --file Module3/Project2_IoT_Telemetry/code/iot_telemetry.js
```

For the Python ACID Asset Ledger:

```bash
source .venv/bin/activate
python3 Module3/Project3_ACID_Asset_Ledger/code/asset_ledger.py
```

Refer to the individual README and installation guides for detailed instructions.

## Conclusion

Module 3 demonstrates practical MongoDB database operations and advanced data management concepts, including aggregation, indexing, IoT data processing, and ACID transaction handling.
