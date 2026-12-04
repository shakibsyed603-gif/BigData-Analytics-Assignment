# Big Data Analytics - Module 2 Case Studies

This module demonstrates Hadoop HDFS operations, MapReduce hashtag analysis and Telecom Call Detail Record analytics.

## Technologies
- Ubuntu 26.04 LTS
- Java 17
- Apache Hadoop 3.4.2
- HDFS
- YARN
- Python 3
- Hadoop Streaming

## Repository Structure

Module2/
|
|-- README.md
|-- INSTALLATION.md
|
|-- Program1_University_Assignments/
|   |-- code/
|   |-- input/
|   |-- output/
|   |-- README.md
|
|-- Program2_Hashtag_Analysis/
|   |-- code/
|   |-- input/
|   |-- output/
|   |-- README.md
|
|-- Project_Telecom_CDR_Analytics/
    |-- code/
    |-- input/
    |-- output/
    |-- README.md
    |-- INSTALLATION.md

## Program 1: University Assignments using HDFS

Demonstrates:
1. Creating HDFS directories using mkdir.
2. Uploading assignments using put.
3. Listing files using ls.
4. Renaming files using mv.
5. Deleting files using rm.
6. Downloading files using get.

Execution:
Navigate to Program1_University_Assignments and run:

chmod +x code/hdfs_operations.sh
./code/hdfs_operations.sh

## Program 2: Hashtag Analysis using MapReduce

Uses Java Mapper, Combiner, Reducer and Driver classes to extract and count hashtags from social media posts.

Execution:
Navigate to Program2_Hashtag_Analysis and run:

chmod +x code/run_hashtag_analysis.sh
./code/run_hashtag_analysis.sh

Expected results:
#ai = 2
#bigdata = 4
#hadoop = 2
#machinelearning = 1

## Project: Telecom CDR Analytics

Implements three milestones:

1. Monthly CDR archival using HDFS.
2. Dropped-call analysis using Mapper, Combiner, KeyFieldBasedPartitioner and two Reducers.
3. Intermediate shuffle compression using GzipCodec.

Execution:
Navigate to Project_Telecom_CDR_Analytics and run:

chmod +x code/run_cdr_pipeline.sh
./code/run_cdr_pipeline.sh

Expected total dropped calls: 14.

## Conclusion

The module demonstrates distributed file storage, data processing, MapReduce programming and telecom call analytics using Apache Hadoop.
