
# Big Data Analytics – Module 5: Apache Spark and PySpark

## 1. Module Overview

This module demonstrates big data processing and analytics using Apache Spark and PySpark.

It covers batch DataFrame processing, Structured Streaming, fraud detection, graph-based PageRank, and text analysis using TF-IDF.

## 2. Technologies Used

- Apache Spark 4.1.3
- PySpark 4.1.3
- Python 3.14
- Apache Spark SQL
- Spark Structured Streaming
- Spark MLlib
- NumPy
- CSV and JSON datasets

## 3. Module Structure

```text
Module5/
├── README.md
├── INSTALLATION.md
├── Program1_Spark_Movie_Reviews/
├── Program2_Page_Popularity/
├── CaseStudy1_Fraud_Detection_Stream/
└── CaseStudy2_Search_PageRank_Indexer/
```

Each practical contains its input dataset, Python implementation, output directory, and README documentation.

## 4. Programs and Case Studies

### Program 1 – Spark Movie Review Analysis

**Objective:** Analyze movie reviews and calculate positive and negative sentiment counts.

**Implementation:**
- Read movie review records from CSV.
- Normalize sentiment labels.
- Calculate overall positive and negative review counts.
- Group sentiment counts by movie title.

**Execution:**

```bash
python3 Module5/Program1_Spark_Movie_Reviews/code/movie_review_analysis.py
```

**Results:**
- Total reviews: 12
- Positive reviews: 7
- Negative reviews: 5

### Program 2 – Website Page Popularity

**Objective:** Identify the most visited website pages using Spark DataFrame operations.

**Implementation:**
- Read page visit records from CSV.
- Group records by page URL.
- Count visits for each page.
- Sort pages by visit count and display the top five.

**Execution:**

```bash
python3 Module5/Program2_Page_Popularity/code/page_popularity.py
```

**Results:**
- Total visits: 20
- Unique pages: 6
- Most visited page: `/home` with 7 visits.

### Case Study 1 – Real-Time Fraud Detection

**Objective:** Develop a transaction monitoring pipeline using Spark Structured Streaming.

**Implementation:**
- Read JSON transaction micro-batches.
- Join transactions with customer risk limits using broadcast join.
- Apply event-time watermarks.
- Aggregate transactions using 5-minute sliding windows with a 1-minute slide.
- Detect risk-limit breaches and transactions across multiple cities.
- Generate simulated card suspension recommendations.

**Execution:**

```bash
python3 Module5/CaseStudy1_Fraud_Detection_Stream/code/fraud_detection_stream.py
```

**Results:**
- Total transactions: 8
- Suspicious cards: C100, C300 and C400
- Normal cards: C200 and C500

### Case Study 2 – Search Engine using PageRank and TF-IDF

**Objective:** Develop a document ranking system using graph analysis and text relevance.

**Implementation:**
- Construct a directed document graph.
- Calculate PageRank with damping factor 0.85.
- Perform 15 PageRank iterations.
- Redistribute rank from dangling nodes.
- Calculate TF-IDF using Tokenizer, HashingTF and IDF.
- Combine normalized PageRank and TF-IDF scores.

**Execution:**

```bash
python3 Module5/CaseStudy2_Search_PageRank_Indexer/code/pagerank_tfidf_indexer.py
```

**Results:**
- Total documents: 7
- Directed edges: 13
- Top-ranked document: Apache Spark
- Final ranking score: 0.751394

## 5. Output Files

Each program and case study saves its execution results in its respective `output/` directory.

## 6. Conclusion

This module demonstrates the use of Apache Spark and PySpark for batch analytics, website popularity analysis, real-time stream processing, fraud detection, graph-based ranking, and text relevance analysis.

The practical implementations provide experience with Spark DataFrames, Structured Streaming, broadcast joins, sliding windows, PageRank, and TF-IDF.
