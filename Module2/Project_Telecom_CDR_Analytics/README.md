# Project: Telecom CDR Analytics

## Objective
To build a distributed Call Detail Record (CDR) archival and analytics pipeline using Hadoop HDFS, YARN and MapReduce.

## Technologies
- Ubuntu 26.04 LTS
- Java 17
- Hadoop 3.4.2
- HDFS
- YARN
- Python 3
- Hadoop Streaming

## Project Milestones

### Milestone 1: Distributed HDFS Storage
- Store November and December telecom CDR logs.
- Organize records using year/month directories.
- Upload monthly files into HDFS.

### Milestone 2: MapReduce Analytics
- Mapper identifies dropped calls.
- Combiner performs local aggregation.
- KeyFieldBasedPartitioner distributes tower records.
- Two Reducers calculate dropped calls per tower.

### Milestone 3: Performance Optimization
- Enable intermediate MapReduce shuffle compression.
- Use Hadoop GzipCodec.
- Generate partitioned reducer output files.

## Input Datasets
- cdr_2026_11.log
- cdr_2026_12.log

Each record contains:
Call ID, timestamp, tower ID, caller, receiver, duration and call status.

## Source Code
- cdr_mapper.py - Identifies dropped calls.
- cdr_combiner.py - Performs local aggregation.
- cdr_reducer.py - Calculates final dropped-call counts.
- run_cdr_pipeline.sh - Executes the complete pipeline.

## Execution

1. Make the pipeline executable:

chmod +x code/run_cdr_pipeline.sh

2. Execute:

./code/run_cdr_pipeline.sh

## Expected Results

| Tower ID | Dropped Calls |
|---|---:|
| TOWER_KA_01 | 3 |
| TOWER_KA_02 | 6 |
| TOWER_KA_03 | 2 |
| TOWER_KA_04 | 3 |

Total CDR records: 20
Total dropped calls: 14
Total completed calls: 6

## Output Files
- cdr_analytics_output.txt
- cdr_pipeline_output.txt

## Conclusion
The project demonstrates distributed telecom CDR storage, dropped-call analysis, data partitioning and intermediate shuffle compression using Hadoop.
