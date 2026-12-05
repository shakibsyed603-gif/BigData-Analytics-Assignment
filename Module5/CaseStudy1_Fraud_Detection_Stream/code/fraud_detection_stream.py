
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import (
    StructType, StructField, StringType,
    DoubleType, TimestampType
)

# 1. Create Spark session
spark = SparkSession.builder \
    .appName("Real-Time Fraud Detection") \
    .master("local[*]") \
    .config("spark.hadoop.fs.defaultFS", "file:///") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# 2. Define transaction schema
schema = StructType([
    StructField("transaction_id", StringType(), True),
    StructField("card_id", StringType(), True),
    StructField("customer_id", StringType(), True),
    StructField("amount", DoubleType(), True),
    StructField("city", StringType(), True),
    StructField("event_time", TimestampType(), True)
])

# 3. Customer risk limits (static reference data)
risk_data = [
    ("U101", 1000.0),
    ("U102", 1000.0),
    ("U103", 600.0),
    ("U104", 1000.0),
    ("U105", 1000.0)
]

risk_limits = spark.createDataFrame(
    risk_data,
    ["customer_id", "risk_limit"]
)

# 4. Read transaction JSON files as a stream
input_path = "Module5/CaseStudy1_Fraud_Detection_Stream/input_stream"

transactions = spark.readStream \
    .schema(schema) \
    .option("maxFilesPerTrigger", 1) \
    .json(input_path)

# 5. Broadcast join with customer risk limits
enriched_transactions = transactions.join(
    F.broadcast(risk_limits),
    on="customer_id",
    how="inner"
)

# 6. Apply watermark and calculate 5-minute sliding windows
windowed_transactions = enriched_transactions \
    .withWatermark("event_time", "10 minutes") \
    .groupBy(
        F.window("event_time", "5 minutes", "1 minute"),
        F.col("card_id")
    ) \
    .agg(
        F.sum("amount").alias("total_amount"),
        F.count("*").alias("transaction_count"),
        F.collect_set("city").alias("cities"),
        F.max("risk_limit").alias("risk_limit")
    )

# 7. Identify suspicious activity and generate alerts
fraud_results = windowed_transactions \
    .withColumn(
        "multiple_cities",
        F.size("cities") > 1
    ) \
    .withColumn(
        "limit_breached",
        F.col("total_amount") > F.col("risk_limit")
    ) \
    .withColumn(
        "fraud_status",
        F.when(
            F.col("multiple_cities") | F.col("limit_breached"),
            F.lit("SUSPICIOUS")
        ).otherwise(F.lit("NORMAL"))
    ) \
    .withColumn(
        "action",
        F.when(
            F.col("fraud_status") == "SUSPICIOUS",
            F.lit("SUSPEND_CARD_IMMEDIATE")
        ).otherwise(F.lit("NO_ACTION"))
    )

# 8. Process each streaming micro-batch
def process_batch(batch_df, batch_id):
    print(f"\n========== MICRO-BATCH {batch_id} ==========")

    rows = batch_df.orderBy("card_id", "window.start").collect()

    if not rows:
        print("No transactions processed in this batch.")
        return

    for row in rows:
        print(
            f"Card: {row['card_id']} | "
            f"Window: {row['window'].start} to {row['window'].end} | "
            f"Transactions: {row['transaction_count']} | "
            f"Amount: Rs.{row['total_amount']:.2f} | "
            f"Cities: {', '.join(sorted(row['cities']))} | "
            f"Risk Limit: Rs.{row['risk_limit']:.2f} | "
            f"Status: {row['fraud_status']} | "
            f"Action: {row['action']}"
        )

# 9. Start streaming query
query = fraud_results.writeStream \
    .outputMode("update") \
    .foreachBatch(process_batch) \
    .trigger(availableNow=True) \
    .start()

query.awaitTermination()

print("\nFraud detection streaming completed.")

spark.stop()
