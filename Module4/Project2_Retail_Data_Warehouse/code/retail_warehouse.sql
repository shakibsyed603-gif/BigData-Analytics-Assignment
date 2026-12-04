SET hive.execution.engine=mr;
SET hive.auto.convert.join=false;
SET hive.exec.mode.local.auto=false;

CREATE DATABASE IF NOT EXISTS retail_warehouse_db;
USE retail_warehouse_db;

CREATE TABLE IF NOT EXISTS customers_dim (
    customer_id STRING,
    customer_name STRING,
    city STRING,
    region STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE;

CREATE TABLE IF NOT EXISTS products_dim (
    product_id STRING,
    product_name STRING,
    category STRING,
    unit_price DOUBLE
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE;

CREATE TABLE IF NOT EXISTS sales_fact (
    sale_id STRING,
    customer_id STRING,
    product_id STRING,
    sale_date STRING,
    quantity INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE;

-- Load input data after creating all tables
LOAD DATA INPATH '/user/retail_warehouse/input/customers.csv'
INTO TABLE customers_dim;

LOAD DATA INPATH '/user/retail_warehouse/input/products.csv'
INTO TABLE products_dim;

LOAD DATA INPATH '/user/retail_warehouse/input/sales.csv'
INTO TABLE sales_fact;

-- Category-wise sales analysis
SELECT
    p.category,
    COUNT(s.sale_id) AS total_transactions,
    SUM(s.quantity) AS total_quantity,
    SUM(s.quantity * p.unit_price) AS total_revenue
FROM sales_fact s
JOIN products_dim p
    ON s.product_id = p.product_id
WHERE s.sale_id <> 'sale_id'
  AND p.product_id <> 'product_id'
GROUP BY p.category;

-- Region-wise sales analysis
SELECT
    c.region,
    COUNT(s.sale_id) AS total_transactions,
    SUM(s.quantity * p.unit_price) AS total_revenue
FROM sales_fact s
JOIN customers_dim c
    ON s.customer_id = c.customer_id
JOIN products_dim p
    ON s.product_id = p.product_id
WHERE s.sale_id <> 'sale_id'
  AND c.customer_id <> 'customer_id'
  AND p.product_id <> 'product_id'
GROUP BY c.region;

-- Monthly sales analysis
SELECT
    SUBSTR(s.sale_date, 1, 7) AS sales_month,
    COUNT(s.sale_id) AS total_transactions,
    SUM(s.quantity) AS total_quantity,
    SUM(s.quantity * p.unit_price) AS total_revenue
FROM sales_fact s
JOIN products_dim p
    ON s.product_id = p.product_id
WHERE s.sale_id <> 'sale_id'
  AND p.product_id <> 'product_id'
GROUP BY SUBSTR(s.sale_date, 1, 7)
ORDER BY sales_month;
