#!/bin/bash
set -euo pipefail

HADOOP_STREAMING_JAR="$HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-3.4.2.jar"
INPUT_PATH="/user/clickstream/input/clickstream.csv"
OUTPUT_PATH="/user/clickstream/output"

hdfs dfs -rm -r -f "$OUTPUT_PATH"

hadoop jar "$HADOOP_STREAMING_JAR" \
    -D stream.num.map.output.key.fields=2 \
    -D mapreduce.job.reduces=1 \
    -input "$INPUT_PATH" \
    -output "$OUTPUT_PATH" \
    -mapper "python3 clickstream_mapper.py" \
    -reducer "python3 clickstream_reducer.py" \
    -file Module4/Project1_Clickstream_ETL/code/clickstream_mapper.py \
    -file Module4/Project1_Clickstream_ETL/code/clickstream_reducer.py

echo "CLICKSTREAM ETL JOB COMPLETED"
