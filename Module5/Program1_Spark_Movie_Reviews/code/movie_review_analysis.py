from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lower, trim, when, count

# Create Spark session
spark = SparkSession.builder \
    .appName("Movie Review Sentiment Analysis") \
    .master("local[*]") \
    .config("spark.hadoop.fs.defaultFS", "file:///") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# Read movie review dataset
input_path = "Module5/Program1_Spark_Movie_Reviews/input/movie_reviews.csv"

reviews = spark.read.csv(
    input_path,
    header=True,
    inferSchema=True
)

# Normalize sentiment labels
reviews = reviews.withColumn(
    "sentiment",
    lower(trim(col("sentiment")))
)

# Display input data
print("\n========== MOVIE REVIEW DATA ==========")
reviews.show(truncate=False)

# Count positive and negative reviews
print("\n========== OVERALL SENTIMENT COUNTS ==========")

sentiment_counts = reviews.groupBy("sentiment") \
    .agg(count("*").alias("total_reviews")) \
    .orderBy("sentiment")

sentiment_counts.show()

# Summarize sentiment counts by movie
print("\n========== SENTIMENT COUNTS BY MOVIE ==========")

movie_summary = reviews.groupBy("movie_title", "sentiment") \
    .agg(count("*").alias("total_reviews")) \
    .orderBy("movie_title", "sentiment")

movie_summary.show()

# Display total number of reviews
print("\n========== TOTAL REVIEWS ==========")
print("Total reviews:", reviews.count())

spark.stop()
