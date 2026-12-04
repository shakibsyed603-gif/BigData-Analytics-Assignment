#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$BASE_DIR"

BUILD_DIR="$BASE_DIR/build"
JAR="$BASE_DIR/output/hashtag-analysis.jar"
HDFS_BASE="/user/$(whoami)/hashtag_analysis"

mkdir -p "$BUILD_DIR" "$BASE_DIR/output"

echo "=== Compiling Java MapReduce programs ==="

javac -classpath "$(hadoop classpath)" \
-d "$BUILD_DIR" code/*.java

echo "=== Creating JAR ==="

jar -cf "$JAR" -C "$BUILD_DIR" .

echo "=== Uploading tweets to HDFS ==="

hdfs dfs -mkdir -p "$HDFS_BASE/input"

hdfs dfs -put -f input/tweets.txt "$HDFS_BASE/input/"

echo "=== Removing previous output ==="

hdfs dfs -rm -r -f "$HDFS_BASE/output"

echo "=== Running MapReduce Job ==="

hadoop jar "$JAR" HashtagDriver \
"$HDFS_BASE/input/tweets.txt" \
"$HDFS_BASE/output" \
2>&1 | tee output/mapreduce_job_output.txt

echo "=== Final Hashtag Counts ==="

hdfs dfs -cat "$HDFS_BASE/output/part-r-00000" \
| tee output/hashtag_counts.txt

echo "=== HASHTAG ANALYSIS COMPLETED SUCCESSFULLY ==="
