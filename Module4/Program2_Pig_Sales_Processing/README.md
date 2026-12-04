# Program 2: Pig Sales Processing

## Objective
Process sales transaction data using Apache Pig and Hadoop MapReduce. Calculate transaction revenue, category-wise sales, and region-wise sales.

## Technologies
- Apache Pig 0.18.0
- Apache Hadoop 3.4.2
- HDFS
- YARN
- Pig Latin

## Project Structure
- `input/sales.csv` - Sample sales transaction dataset.
- `code/sales_processing.pig` - Pig Latin processing script.
- `output/pig_sales_processing_output.txt` - Execution log and results.

## Processing Steps
1. Load the CSV dataset from HDFS using PigStorage.
2. Filter out the CSV header.
3. Calculate revenue for each transaction using quantity multiplied by unit price.
4. Group transactions by product category and calculate total revenue.
5. Group transactions by region and calculate total revenue.
6. Display transaction-level, category-wise, and region-wise results.

## Execution

Start Hadoop HDFS and YARN services first.

From the repository root, upload the input file:

```bash
hdfs dfs -mkdir -p /user/pig/sales/input
hdfs dfs -put -f Module4/Program2_Pig_Sales_Processing/input/sales.csv /user/pig/sales/input/

cat > Module4/Program2_Pig_Sales_Processing/README.md <<'EOF'
# Program 2: Pig Sales Processing

## Objective
Process sales transaction data using Apache Pig and Hadoop MapReduce. Calculate transaction revenue, category-wise sales, and region-wise sales.

## Technologies Used
- Apache Pig 0.18.0
- Apache Hadoop 3.4.2
- HDFS
- YARN
- Pig Latin

## Project Structure
```text
Program2_Pig_Sales_Processing/
├── README.md
├── input/
│   └── sales.csv
├── code/
│   └── sales_processing.pig
└── output/
    └── pig_sales_processing_output.txt
```

## Processing Steps
1. Load the sales CSV dataset from HDFS using PigStorage.
2. Remove the CSV header row.
3. Calculate total revenue for each transaction.
4. Group transactions by product category.
5. Calculate category-wise transaction count and revenue.
6. Group transactions by region.
7. Calculate region-wise transaction count and revenue.
8. Display all processed results.

## Revenue Formula
Total Revenue = Quantity × Unit Price

## Execution Steps

### Step 1: Upload the input file to HDFS
```bash
hdfs dfs -mkdir -p /user/pig/sales/input
hdfs dfs -put -f Module4/Program2_Pig_Sales_Processing/input/sales.csv /user/pig/sales/input/
```

### Step 2: Run the Pig program
Execute from the repository root:

```bash
pig -x mapreduce Module4/Program2_Pig_Sales_Processing/code/sales_processing.pig
```

## Results

### Category-wise Sales

| Category | Transactions | Total Revenue |
|---|---:|---:|
| Electronics | 6 | 241800 |
| Furniture | 4 | 57000 |

### Region-wise Sales

| Region | Transactions | Total Revenue |
|---|---:|---:|
| South | 4 | 128800 |
| North | 2 | 90000 |
| East | 2 | 50000 |
| West | 2 | 30000 |

### Overall Sales
- Total transactions: 10
- Total revenue: 298800

## Execution Status
Successfully executed using Apache Pig in Hadoop MapReduce mode through YARN. All three MapReduce jobs completed successfully.

## Output
The execution log and processed results are saved in:

`output/pig_sales_processing_output.txt`
