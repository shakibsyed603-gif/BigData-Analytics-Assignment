
# Program 2 – Website Page Popularity Analysis

## 1. Objective

To analyze website visit records using Apache Spark and PySpark, calculate the number of visits for each webpage, and identify the five most visited pages.

## 2. Technologies Used

- Apache Spark 4.1.3
- PySpark
- Python 3.14
- CSV dataset

## 3. Input Dataset

File: `input/page_visits.csv`

The dataset contains 20 website visit records with the following fields:

- `visit_id` – Unique visit identifier
- `user_id` – User identifier
- `page_url` – Visited webpage URL
- `visit_time` – Date and time of the visit

## 4. Implementation

The PySpark program performs the following operations:

1. Creates a local Spark session.
2. Reads the CSV dataset using Spark DataFrame API.
3. Groups website visits by `page_url`.
4. Counts the total visits for each webpage.
5. Sorts webpages by visit count in descending order.
6. Displays the top five most visited pages.

When two pages have the same visit count, they are sorted alphabetically by URL.

## 5. Execution Command

Run the program from the project root directory:

```bash
python3 Module5/Program2_Page_Popularity/code/page_popularity.py
```

## 6. Results

Total website visits processed: **20**

Total unique pages: **6**

### Page Visit Summary

| Page URL | Total Visits |
|---|---:|
| /home | 7 |
| /products | 6 |
| /blog | 2 |
| /contact | 2 |
| /services | 2 |
| /about | 1 |

### Top 5 Most Visited Pages

| Rank | Page URL | Total Visits |
|---:|---|---:|
| 1 | /home | 7 |
| 2 | /products | 6 |
| 3 | /blog | 2 |
| 4 | /contact | 2 |
| 5 | /services | 2 |

## 7. Output File

The execution results are saved in:

`output/program2_output.txt`

## 8. Conclusion

The program successfully uses Apache Spark DataFrame operations to process website visit data, calculate page popularity, and rank the five most visited webpages.
