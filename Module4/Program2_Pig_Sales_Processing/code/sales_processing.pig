-- Load sales data
sales = LOAD 'hdfs://localhost:9000/user/pig/sales/input/sales.csv'
USING PigStorage(',')
AS (
    transaction_id:chararray,
    product:chararray,
    category:chararray,
    quantity:int,
    unit_price:double,
    region:chararray
);

-- Remove CSV header
sales_data = FILTER sales BY transaction_id != 'transaction_id';

-- Calculate total sales for each transaction
sales_with_revenue = FOREACH sales_data GENERATE
    transaction_id,
    product,
    category,
    quantity,
    unit_price,
    region,
    (quantity * unit_price) AS total_revenue;

-- Group sales by category
grouped_category = GROUP sales_with_revenue BY category;

-- Calculate category-wise sales
category_summary = FOREACH grouped_category GENERATE
    group AS category,
    COUNT(sales_with_revenue) AS total_transactions,
    SUM(sales_with_revenue.total_revenue) AS total_revenue;

-- Group sales by region
grouped_region = GROUP sales_with_revenue BY region;

-- Calculate region-wise sales
region_summary = FOREACH grouped_region GENERATE
    group AS region,
    COUNT(sales_with_revenue) AS total_transactions,
    SUM(sales_with_revenue.total_revenue) AS total_revenue;

-- Display results
DUMP sales_with_revenue;
DUMP category_summary;
DUMP region_summary;
