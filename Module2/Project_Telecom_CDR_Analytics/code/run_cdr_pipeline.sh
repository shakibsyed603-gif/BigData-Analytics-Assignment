#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$BASE_DIR"

STREAMING_JAR=$(find "$HADOOP_HOME/share/hadoop/tools/lib" \
    -maxdepth 1 -name 'hadoop-streaming-*.jar' -print -quit)

if [[ -z "$STREAMING_JAR" ]]; then
    echo "ERROR: Hadoop Streaming JAR not found."
    exit 1
fi

ARCHIVE="/telecom/cdr/archive/2026"
NOV_DIR="$ARCHIVE/11"
DEC_DIR="$ARCHIVE/12"
OUTPUT_DIR="/telecom/cdr/output"

echo "===== MILESTONE 1: HDFS MONTHLY ARCHIVAL ====="

hdfs dfs -mkdir -p "$NOV_DIR" "$DEC_DIR"

hdfs dfs -put -f input/cdr_2026_11.log "$NOV_DIR/"
hdfs dfs -put -f input/cdr_2026_12.log "$DEC_DIR/"

echo "Monthly CDR files uploaded successfully."

hdfs dfs -ls -R "$ARCHIVE"

echo ""
echo "===== MILESTONE 2: MAPREDUCE ANALYTICS ====="

if hdfs dfs -test -e "$OUTPUT_DIR"; then
    hdfs dfs -rm -r "$OUTPUT_DIR"
fi

hadoop jar "$STREAMING_JAR" \
    -D mapreduce.job.name=Telecom_CDR_Dropped_Calls_Analytics \
    -D mapreduce.job.reduces=2 \
    -D mapreduce.partition.keypartitioner.options=-k1,1 \
    -D mapreduce.map.output.compress=true \
    -D mapreduce.map.output.compress.codec=org.apache.hadoop.io.compress.GzipCodec \
    -files "$BASE_DIR/code/cdr_mapper.py,$BASE_DIR/code/cdr_combiner.py,$BASE_DIR/code/cdr_reducer.py" \
    -mapper "python3 cdr_mapper.py" \
    -combiner "python3 cdr_combiner.py" \
    -reducer "python3 cdr_reducer.py" \
    -partitioner org.apache.hadoop.mapred.lib.KeyFieldBasedPartitioner \
    -input "$ARCHIVE/*/*.log" \
    -output "$OUTPUT_DIR"

echo ""
echo "===== MILESTONE 3: PARTITIONED OUTPUT ====="

hdfs dfs -ls "$OUTPUT_DIR"

echo ""
echo "===== DROPPED CALLS PER TOWER ====="

hdfs dfs -cat "$OUTPUT_DIR"/part-* \
    | sort -k2,2nr -k1,1 \
    | tee output/cdr_analytics_output.txt

echo ""
echo "TELECOM CDR ANALYTICS COMPLETED SUCCESSFULLY"
