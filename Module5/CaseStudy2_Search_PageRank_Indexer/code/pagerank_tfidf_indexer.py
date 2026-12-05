
import os
from collections import defaultdict

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import DoubleType
from pyspark.ml.feature import Tokenizer, HashingTF, IDF


# --------------------------------------------------
# 1. Initialize Spark
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_FILE = os.path.join(BASE_DIR, "input", "wiki_docs.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

spark = (
    SparkSession.builder
    .appName("SearchEnginePageRankTFIDF")
    .master("local[*]")
    .config("spark.hadoop.fs.defaultFS", "file:///")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

print("\n========== SEARCH ENGINE: PAGERANK + TF-IDF ==========\n")


# --------------------------------------------------
# 2. Read documents
# --------------------------------------------------

documents = (
    spark.read
    .option("header", True)
    .option("inferSchema", False)
    .csv(INPUT_FILE)
    .fillna({"outlinks": ""})
)

documents = documents.cache()

print("1. DOCUMENT COLLECTION")
documents.select("doc_id", "title").show(truncate=False)

document_rows = documents.select(
    "doc_id", "title", "body", "outlinks"
).collect()

doc_ids = [row["doc_id"] for row in document_rows]
doc_count = len(doc_ids)

if doc_count == 0:
    raise ValueError("No documents found in the input dataset.")

valid_ids = set(doc_ids)


# --------------------------------------------------
# 3. Build directed document graph
# --------------------------------------------------

edges_list = []

for row in document_rows:
    source = row["doc_id"]

    targets = [
        target.strip()
        for target in row["outlinks"].split("|")
        if target.strip() in valid_ids
    ]

    for target in targets:
        edges_list.append((source, target))

edges = spark.createDataFrame(
    edges_list, ["source", "destination"]
)

print("\n2. DIRECTED DOCUMENT GRAPH")
edges.show(truncate=False)

print("Total documents:", doc_count)
print("Total directed edges:", len(edges_list))


# --------------------------------------------------
# 4. Calculate PageRank
# --------------------------------------------------

damping = 0.85
iterations = 15

outgoing = defaultdict(list)

for source, destination in edges_list:
    outgoing[source].append(destination)

ranks = {doc_id: 1.0 / doc_count for doc_id in doc_ids}

for iteration in range(iterations):

    new_ranks = {
        doc_id: (1.0 - damping) / doc_count
        for doc_id in doc_ids
    }

    dangling_mass = sum(
        ranks[doc_id]
        for doc_id in doc_ids
        if not outgoing[doc_id]
    )

    for doc_id in doc_ids:
        new_ranks[doc_id] += damping * dangling_mass / doc_count

    for source in doc_ids:
        destinations = outgoing[source]

        if destinations:
            contribution = (
                damping * ranks[source] / len(destinations)
            )

            for destination in destinations:
                new_ranks[destination] += contribution

    ranks = new_ranks

print("\n3. PAGERANK RESULTS")
print("Damping factor:", damping)
print("Iterations:", iterations)
print("Dangling-node rank redistribution: Enabled")

pagerank_data = [
    (doc_id, float(rank))
    for doc_id, rank in ranks.items()
]

pagerank_df = spark.createDataFrame(
    pagerank_data, ["doc_id", "pagerank"]
)

pagerank_df.orderBy(
    F.desc("pagerank")
).show(truncate=False)


# --------------------------------------------------
# 5. Calculate TF-IDF using Spark MLlib
# --------------------------------------------------

print("\n4. TF-IDF PROCESSING")

tokenizer = Tokenizer(
    inputCol="body",
    outputCol="words"
)

tokenized = tokenizer.transform(documents)

hashing_tf = HashingTF(
    inputCol="words",
    outputCol="raw_features",
    numFeatures=4096
)

featured = hashing_tf.transform(tokenized)

idf = IDF(
    inputCol="raw_features",
    outputCol="tfidf_features"
)

idf_model = idf.fit(featured)

tfidf_documents = idf_model.transform(featured)

print("Tokenizer, HashingTF and IDF completed.")


# --------------------------------------------------
# 6. Calculate query relevance
# --------------------------------------------------

search_query = "spark big data analytics"

query_df = spark.createDataFrame(
    [(search_query,)],
    ["body"]
)

query_tokens = tokenizer.transform(query_df)

query_features = hashing_tf.transform(query_tokens)

query_vector_df = idf_model.transform(query_features)

query_vector = (
    query_vector_df
    .select("tfidf_features")
    .first()["tfidf_features"]
)


def cosine_similarity(document_vector):
    if document_vector is None or query_vector is None:
        return 0.0

    dot_product = float(
        document_vector.dot(query_vector)
    )

    denominator = (
        float(document_vector.norm(2))
        * float(query_vector.norm(2))
    )

    if denominator == 0:
        return 0.0

    return dot_product / denominator


cosine_udf = F.udf(cosine_similarity, DoubleType())

tfidf_scores = (
    tfidf_documents
    .withColumn(
        "tfidf_score",
        cosine_udf(F.col("tfidf_features"))
    )
    .select("doc_id", "tfidf_score")
)

print("Search query:", search_query)


# --------------------------------------------------
# 7. Combine PageRank and TF-IDF
# --------------------------------------------------

combined = (
    pagerank_df
    .join(tfidf_scores, on="doc_id")
)

max_rank = pagerank_df.agg(
    F.max("pagerank")
).first()[0]

if max_rank and max_rank > 0:
    combined = combined.withColumn(
        "normalized_pagerank",
        F.col("pagerank") / F.lit(max_rank)
    )
else:
    combined = combined.withColumn(
        "normalized_pagerank",
        F.lit(0.0)
    )

combined = combined.withColumn(
    "final_score",
    0.6 * F.col("normalized_pagerank")
    + 0.4 * F.col("tfidf_score")
)

final_index = (
    combined
    .join(
        documents.select("doc_id", "title"),
        on="doc_id"
    )
    .select(
        "doc_id",
        "title",
        "pagerank",
        "tfidf_score",
        "final_score"
    )
    .orderBy(F.desc("final_score"))
)

print("\n5. FINAL SEARCH RANKING")
final_index.show(truncate=False)


# --------------------------------------------------
# 8. Save results
# --------------------------------------------------

output_file = os.path.join(
    OUTPUT_DIR,
    "case_study2_output.txt"
)

with open(output_file, "w", encoding="utf-8") as file:
    file.write("SEARCH ENGINE: PAGERANK + TF-IDF\n")
    file.write("=" * 65 + "\n\n")

    file.write(f"Search query: {search_query}\n")
    file.write(f"Total documents: {doc_count}\n")
    file.write(f"Total directed edges: {len(edges_list)}\n")
    file.write(f"PageRank damping factor: {damping}\n")
    file.write(f"PageRank iterations: {iterations}\n")
    file.write("Dangling-node redistribution: Enabled\n\n")

    file.write("FINAL SEARCH RANKING\n")
    file.write("-" * 65 + "\n")

    for row in final_index.collect():
        file.write(
            f"{row['doc_id']} | {row['title']} | "
            f"PageRank: {row['pagerank']:.6f} | "
            f"TF-IDF: {row['tfidf_score']:.6f} | "
            f"Final Score: {row['final_score']:.6f}\n"
        )

    file.write("\nScoring formula:\n")
    file.write("Final Score = 0.6 * Normalized PageRank + 0.4 * TF-IDF\n")

print("\nResults saved to:", output_file)
print("\nSearch engine processing completed successfully.")

spark.stop()
