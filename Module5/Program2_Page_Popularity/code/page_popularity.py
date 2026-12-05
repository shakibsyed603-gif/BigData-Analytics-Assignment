
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count

# Create Spark session
spark = SparkSession.builder \
    .appName("Website Page Popularity Analysis") \
    .master("local[*]") \
    .config("spark.hadoop.fs.defaultFS", "file:///") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# Read website visit dataset
input_path = "Module5/Program2_Page_Popularity/input/page_visits.csv"

visits = spark.read.csv(
    input_path,
    header=True,
    inferSchema=True
)

# Display input data
print("\n========== WEBSITE VISIT DATA ==========")
visits.show(truncate=False)

# Count visits for each page URL
print("\n========== PAGE VISIT COUNTS ==========")

page_counts = visits.groupBy("page_url") \
    .agg(count("*").alias("total_visits")) \
    .orderBy(col("total_visits").desc(), col("page_url").asc())

page_counts.show()

# Identify the top 5 most visited pages
print("\n========== TOP 5 MOST VISITED PAGES ==========")

top_pages = page_counts.limit(5)
top_pages.show()

# Display total visits
print("\n========== TOTAL WEBSITE VISITS ==========")
print("Total visits:", visits.count())

spark.stop()
