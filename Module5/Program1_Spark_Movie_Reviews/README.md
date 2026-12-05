
# Program 1 – Movie Review Sentiment Analysis

## 1. Objective

To analyze movie reviews using Apache Spark and PySpark DataFrames, classify reviews by sentiment, and calculate sentiment counts for each movie.

## 2. Technologies Used

- Apache Spark 4.1.3
- PySpark
- Python 3.14
- CSV dataset

## 3. Input Dataset

File: `input/movie_reviews.csv`

The dataset contains 12 movie reviews with the following fields:

- review_id
- movie_title
- review_text
- sentiment

## 4. Implementation

The PySpark program performs the following operations:

1. Creates a local Spark session.
2. Reads the movie review CSV file into a Spark DataFrame.
3. Normalizes sentiment labels using lowercase conversion and whitespace trimming.
4. Groups reviews by sentiment to calculate positive and negative counts.
5. Groups reviews by movie title and sentiment to generate movie-wise summaries.
6. Calculates the total number of reviews.

## 5. Execution

Run the following command from the project root:

```bash
python3 Module5/Program1_Spark_Movie_Reviews/code/movie_review_analysis.py
```

## 6. Results

- Total reviews: 12
- Positive reviews: 7
- Negative reviews: 5

### Movie-wise Sentiment Summary

| Movie | Positive | Negative |
|---|---:|---:|
| Avatar | 1 | 1 |
| Inception | 2 | 1 |
| Interstellar | 2 | 1 |
| Joker | 1 | 1 |
| Titanic | 1 | 1 |

## 7. Output

Execution results are saved in:

`output/program1_output.txt`

## 8. Conclusion

The program successfully uses Apache Spark DataFrame operations to process movie reviews, normalize sentiment labels, and generate overall and movie-wise sentiment statistics.

