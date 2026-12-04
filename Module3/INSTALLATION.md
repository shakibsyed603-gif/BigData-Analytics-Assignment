# Module 3 – Installation Guide

## 1. Prerequisites

Install the following software:

- Ubuntu 26.04 LTS (WSL2)
- MongoDB Community Server 9.0.8
- MongoDB Shell (mongosh) 2.14.3
- Python 3.14
- PyMongo 4.20.2

## 2. Verify MongoDB

Check the MongoDB server version:

```bash
mongod --version
```

Check the MongoDB Shell version:

```bash
mongosh --version
```

Ensure the MongoDB service is running:

```bash
sudo systemctl status mongod
```

If it is not running, start it:

```bash
sudo systemctl start mongod
```

## 3. Verify Python

Check the Python version:

```bash
python3 --version
```

## 4. Set Up Python Environment

Navigate to the repository root:

```bash
cd ~/BigData_Assignment
```

Activate the existing virtual environment:

```bash
source .venv/bin/activate
```

If PyMongo is not installed, install it:

```bash
python3 -m pip install pymongo
```

Verify the installed version:

```bash
python3 -m pip show pymongo
```

## 5. Configure MongoDB Replica Set

The ACID Asset Ledger project requires MongoDB replica-set support for multi-document transactions.

The replica set used in this project is:

- Replica set name: `rs0`
- MongoDB address: `127.0.0.1:27017`

Check the replica-set status:

```bash
mongosh --quiet --eval 'rs.status().members.map(m => ({name:m.name, state:m.stateStr}))'
```

The local member should show `PRIMARY`.

The replica set must be initialized and configured before running Project 3. On a fresh installation, follow the MongoDB replica-set setup instructions in `Project3_ACID_Asset_Ledger/INSTALLATION.md`.

## 6. Run the Programs

Execute the MongoDB JavaScript programs from the repository root:

```bash
mongosh --quiet --file Module3/Program1_Library_Management/code/library_management.js

mongosh --quiet --file Module3/Program2_Student_Performance/code/student_performance.js

mongosh --quiet --file Module3/Project1_Ecommerce_Catalog/code/ecommerce_catalog.js

mongosh --quiet --file Module3/Project2_IoT_Telemetry/code/iot_telemetry.js
```

Run the Python ACID Asset Ledger:

```bash
source .venv/bin/activate
python3 Module3/Project3_ACID_Asset_Ledger/code/asset_ledger.py
```

## 7. Execution Outputs

The output of each program is saved in its respective `output/` directory.

Refer to the individual project README files for program details and expected results.

## 8. Conclusion

This guide provides the environment setup and execution instructions for all five programs and projects in Module 3.
