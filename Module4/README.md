# Module 4 – Hive and Pig Data Processing

## 1. Module Overview

This module focuses on large-scale data processing and analytics using Apache Hadoop, Hive, and Pig.

It includes two practical programs and two projects that demonstrate SQL-based data analysis, data processing using Pig Latin, Hadoop Streaming, and data warehousing using Apache Hive.

## 2. Technologies Used

- Apache Hadoop 3.4.2
- Apache Hive 4.1.0
- Apache Pig 0.18.0
- HDFS
- YARN
- Hadoop Streaming
- HiveQL
- Pig Latin
- Python
- Java 17
- Ubuntu on WSL2

## 3. Module Structure

### Program 1 – Hive Employee Salary Analysis

**Folder:** `Program1_Hive_Employee_Salary/`

This program uses Apache Hive to analyze employee salary information.

Main operations:
- Create a Hive database and employee table.
- Load employee records from a CSV file.
- Calculate department-wise employee count and salary statistics.
- Calculate overall salary statistics.

**Output:** Department-wise and overall salary analysis.

### Program 2 – Pig Sales Processing

**Folder:** `Program2_Pig_Sales_Processing/`

This program uses Apache Pig and Pig Latin to process sales transaction data.

Main operations:
- Load sales records from CSV.
- Calculate transaction revenue.
- Group sales by product category.
- Analyze revenue by region.

**Output:** Total revenue, category-wise sales, and region-wise sales.

### Project 1 – Clickstream ETL

**Folder:** `Project1_Clickstream_ETL/`

This project processes website clickstream event data using Hadoop Streaming and Python.

Main operations:
- Read website event records.
- Process data using a Python mapper and reducer.
- Analyze device usage.
- Count event types and page visits.
- Analyze session and user activity.

**Output:** Device-wise, event-wise, page-wise, session-wise, and user-wise analytics.

### Project 2 – Retail Data Warehouse

**Folder:** `Project2_Retail_Data_Warehouse/`

This project implements a Retail Data Warehouse using Apache Hive and Hadoop.

Main operations:
- Create customer and product dimension tables.
- Create a sales fact table.
- Load customer, product, and sales datasets.
- Analyze category-wise sales.
- Analyze region-wise sales.
- Generate monthly sales reports.

**Output:** Category-wise, region-wise, and monthly sales analysis.

## 4. Learning Outcomes

After completing this module, the following concepts were practiced:

- Creating databases and tables using Apache Hive.
- Writing HiveQL queries for analytical operations.
- Processing structured datasets using Apache Pig.
- Understanding Pig Latin operations such as LOAD, GROUP, FOREACH, and DUMP.
- Implementing Hadoop Streaming with Python mapper and reducer scripts.
- Understanding ETL workflows.
- Designing a basic Star Schema data warehouse.
- Performing large-scale data processing using Hadoop and YARN.

## 5. Conclusion

Module 4 demonstrates practical data processing and analytics using Apache Hadoop, Hive, and Pig. The programs and projects cover employee salary analysis, sales processing, clickstream analytics, and retail data warehousing.

**Module Status: Successfully Completed**
