# Project 2 – Retail Data Warehouse using Apache Hive

## 1. Project Overview

This project implements a Retail Data Warehouse using Apache Hive and Hadoop. It follows a simple Star Schema to organize customer, product, and sales information.

The project performs sales analysis based on product category, customer region, and monthly sales performance.

## 2. Technologies Used

- Apache Hadoop 3.4.2
- Apache Hive 4.1.0
- HDFS
- HiveQL
- Java 17
- Ubuntu on WSL2

## 3. Data Warehouse Schema

The warehouse contains three tables:

### Customer Dimension – `customers_dim`

- customer_id
- customer_name
- city
- region

### Product Dimension – `products_dim`

- product_id
- product_name
- category
- unit_price

### Sales Fact – `sales_fact`

- sale_id
- customer_id
- product_id
- sale_date
- quantity

## 4. Input Datasets

The project uses three CSV files stored in the `input/` directory:

- `customers.csv` – 5 customer records
- `products.csv` – 5 product records
- `sales.csv` – 12 sales transactions

## 5. Project Structure

```text
Project2_Retail_Data_Warehouse/
├── README.md
├── input/
│   ├── customers.csv
│   ├── products.csv
│   └── sales.csv
├── code/
│   └── retail_warehouse.sql
└── output/
    ├── category_sales_analysis.txt
    ├── region_sales_analysis.txt
    └── monthly_sales_analysis.txt
```

## 6. Execution Steps

### Step 1: Start Hadoop Services

```bash
start-dfs.sh
start-yarn.sh
```

### Step 2: Upload Input Files to HDFS

Create the HDFS input directory:

```bash
hdfs dfs -mkdir -p /user/retail_warehouse/input
```

Upload the CSV files:

```bash
hdfs dfs -put Module4/Project2_Retail_Data_Warehouse/input/customers.csv /user/retail_warehouse/input/
hdfs dfs -put Module4/Project2_Retail_Data_Warehouse/input/products.csv /user/retail_warehouse/input/
hdfs dfs -put Module4/Project2_Retail_Data_Warehouse/input/sales.csv /user/retail_warehouse/input/
```

Verify the files:

```bash
hdfs dfs -ls /user/retail_warehouse/input
```

### Step 3: Start HiveServer2

Open a separate Ubuntu terminal and run:

```bash
hiveserver2
```

Keep this terminal running.

### Step 4: Connect to Hive Using Beeline

In another Ubuntu terminal:

```bash
beeline -u jdbc:hive2://localhost:10000/default
```

### Step 5: Execute the SQL Script

At the Beeline prompt, run:

```sql
!run Module4/Project2_Retail_Data_Warehouse/code/retail_warehouse.sql
```

The SQL script creates the database and tables, loads the input datasets, and performs the sales analysis queries.

Exit Beeline:

```sql
!quit
```

## 7. Analysis Results

### 7.1 Category-wise Sales Analysis

| Category | Transactions | Quantity Sold | Revenue |
|---|---:|---:|---:|
| Accessories | 3 | 9 | 18,000 |
| Electronics | 5 | 6 | 210,000 |
| Furniture | 4 | 8 | 49,000 |

### 7.2 Region-wise Sales Analysis

| Region | Transactions | Revenue |
|---|---:|---:|
| East | 2 | 21,000 |
| North | 2 | 59,000 |
| South | 6 | 132,000 |
| West | 2 | 65,000 |

### 7.3 Monthly Sales Analysis

| Month | Transactions | Quantity Sold | Revenue |
|---|---:|---:|---:|
| 2026-11 | 5 | 9 | 159,000 |
| 2026-12 | 7 | 14 | 118,000 |

### Overall Summary

- Total transactions: 12
- Total quantity sold: 23
- Total revenue: ₹277,000

## 8. Output Files

The analysis results are saved in the `output/` directory:

- `category_sales_analysis.txt`
- `region_sales_analysis.txt`
- `monthly_sales_analysis.txt`

## 9. Important Note for Re-execution

The SQL script uses Hive's `LOAD DATA INPATH` command, which moves the input files from the HDFS staging directory into Hive table storage.

To execute the project again:

1. Truncate the three existing tables.
2. Upload the three CSV files to the HDFS input directory again.
3. Execute the SQL script using Beeline.

This prevents duplicate records and ensures that the input files are available for loading.

## 10. Conclusion

The Retail Data Warehouse project was successfully implemented using Apache Hadoop and Hive. The Star Schema organizes customer, product, and sales data, while HiveQL queries provide category-wise, region-wise, and monthly sales analysis.

The project demonstrates how a data warehouse supports structured data storage and analytical reporting of retail transactions.

**Project Status: Successfully Completed**
