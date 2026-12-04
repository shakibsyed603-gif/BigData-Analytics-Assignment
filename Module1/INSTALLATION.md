# Installation and Setup Guide

Tested on Ubuntu 26.04 LTS using WSL2.

## 1. Python 3

Check installation:

```bash
python3 --version
```

Install if required:

```bash
sudo apt update
sudo apt install -y python3
```

## 2. MySQL Server

Install:

```bash
sudo apt install -y mysql-server
```

Start the service:

```bash
sudo service mysql start
```

Verify:

```bash
mysql --version
sudo mysql -e "SELECT VERSION();"
```

## 3. MongoDB Community Edition

MongoDB 9.0 repository is configured for Ubuntu 26.04.

Install:

```bash
sudo apt update
sudo apt install -y mongodb-org
```

Start MongoDB:

```bash
sudo service mongod start
```

Verify:

```bash
mongosh --version
mongod --version
mongosh --quiet --eval 'db.runCommand({ ping: 1 })'
```

## 4. Run the Practical Programs

Navigate to the Module1 directory.

Program 1:

```bash
python3 Program1_Online_Shopping/code/analyze_ecommerce.py
```

Program 2 - MySQL:

```bash
sudo mysql -t < Program2_Student_DB_Migration/code/mysql_students.sql
```

Program 2 - MongoDB:

```bash
mongosh --quiet --file Program2_Student_DB_Migration/code/mongodb_students.js
```

## 5. Software Requirements

- Ubuntu 26.04 LTS
- Python 3
- MySQL Server 8.4
- MongoDB Community Server 9.0
- MongoDB Shell (mongosh)
