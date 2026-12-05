
# Case Study 1 – Real-Time Fraud Detection using Spark Structured Streaming

## 1. Objective

To develop a real-time fraud detection pipeline using Apache Spark Structured Streaming. The system processes credit card transactions, checks customer risk limits, analyzes transaction activity over sliding time windows, and identifies suspicious transactions.

## 2. Technologies Used

- Apache Spark 4.1.3
- PySpark Structured Streaming
- Python 3.14
- JSON transaction dataset
- Spark SQL DataFrame API

## 3. Input Dataset

File: `input_stream/batch_01.json`

The dataset contains 8 sample credit card transactions with the following fields:

- `transaction_id` – Unique transaction identifier
- `card_id` – Credit card identifier
- `customer_id` – Customer identifier
- `amount` – Transaction amount
- `city` – Transaction location
- `event_time` – Transaction timestamp

## 4. Implementation

### 4.1 Streaming Ingestion

Spark Structured Streaming reads transaction JSON files as micro-batches using a defined schema.

### 4.2 Broadcast Join

A static customer risk-limit DataFrame is created and joined with the incoming transaction stream using `F.broadcast()`.

This makes customer risk limits available during transaction analysis.

### 4.3 Watermark and Sliding Window

The program applies a 10-minute event-time watermark and groups transactions into 5-minute windows that slide every 1 minute.

The following details are calculated for each card and window:

- Total transaction amount
- Number of transactions
- Set of transaction cities
- Customer risk limit

### 4.4 Fraud Detection

The system identifies suspicious activity when:

- The total transaction amount exceeds the customer's risk limit.
- Transactions occur in multiple cities within the same window.

Suspicious windows generate the action:

`SUSPEND_CARD_IMMEDIATE`

Normal windows generate:

`NO_ACTION`

The suspension action is a simulated recommendation and does not block a real bank card.

### 4.5 Micro-Batch Processing

The `foreachBatch` operation processes each available micro-batch and prints the fraud analysis results.

The query uses the `availableNow` trigger to process available input files and terminate automatically.

## 5. Execution Command

Run from the project root directory:

```bash
python3 Module5/CaseStudy1_Fraud_Detection_Stream/code/fraud_detection_stream.py
```

## 6. Results

Total input transactions: **8**

### Fraud Detection Summary

| Card ID | Detected Activity | Status |
|---|---|---|
| C100 | ₹1,150 exceeds ₹1,000 risk limit; multiple cities | Suspicious |
| C200 | ₹250 across transactions in one city | Normal |
| C300 | ₹700 exceeds ₹600 risk limit | Suspicious |
| C400 | Transactions from Hubballi and Pune | Suspicious |
| C500 | ₹250 transaction in Bengaluru | Normal |

Suspicious cards generated the `SUSPEND_CARD_IMMEDIATE` recommendation.

The sliding windows can produce repeated alerts for the same card because the windows overlap.

## 7. Output File

Execution results are saved in:

`output/case_study1_output.txt`

## 8. Conclusion

The case study successfully demonstrates streaming transaction ingestion, broadcast joins, event-time watermarks, sliding-window aggregation, and rule-based fraud detection using Apache Spark Structured Streaming.
