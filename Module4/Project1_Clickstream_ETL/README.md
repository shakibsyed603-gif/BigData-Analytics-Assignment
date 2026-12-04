# Project 1 - Clickstream ETL using Hadoop MapReduce

## Objective
To process website clickstream data using Hadoop MapReduce and Python. Extract, clean, transform, and analyze website activity to understand page views, user activity, sessions, devices, and event types.

## Technologies Used
- Apache Hadoop 3.4.2
- Hadoop Distributed File System (HDFS)
- YARN
- Hadoop Streaming
- Python 3
- MapReduce

## Dataset
The `clickstream.csv` file contains 15 website activity records with:
- Event ID
- User ID
- Session ID
- Timestamp
- Page
- Event Type
- Device

## Project Structure
```text
Project1_Clickstream_ETL/
├── README.md
├── input/
│   └── clickstream.csv
├── code/
│   ├── clickstream_mapper.py
│   ├── clickstream_reducer.py
│   └── run_clickstream_etl.sh
└── output/
    ├── clickstream_analytics_output.txt
    └── clickstream_etl_execution.log
```

## ETL Processing Steps

1. **Extract:** Read clickstream records from CSV stored in HDFS.
2. **Transform:** Skip the header, validate records, and generate analytics keys using the Python mapper.
3. **Aggregate:** Use the reducer to calculate page-wise views, device-wise activity, event-type counts, and distinct users and sessions.
4. **Load:** Store the aggregated results in HDFS.

## Analytics Performed

### Event Analysis

| Event Type | Count |
|---|---:|
| Page Views | 12 |
| Clicks | 3 |

### Device Analysis

| Device | Events |
|---|---:|
| Mobile | 7 |
| Desktop | 5 |
| Tablet | 3 |

### Page-wise Views

| Page | Views |
|---|---:|
| /home | 7 |
| /products | 3 |
| /about | 1 |
| /cart | 1 |

### User and Session Analysis
- Unique users: 7
- Unique sessions: 7
- Total events: 15

## Execution Steps

### Step 1: Start Hadoop
Ensure HDFS and YARN services are running.

### Step 2: Upload the input dataset to HDFS

From the repository root, run:

```bash
hdfs dfs -mkdir -p /user/clickstream/input
hdfs dfs -put -f Module4/Project1_Clickstream_ETL/input/clickstream.csv /user/clickstream/input/
```

### Step 3: Execute the ETL job

```bash
Module4/Project1_Clickstream_ETL/code/run_clickstream_etl.sh
```

### Step 4: View the output

```bash
hdfs dfs -cat /user/clickstream/output/part-00000
```

## Output Files
- `output/clickstream_analytics_output.txt` - Final analytics results.
- `output/clickstream_etl_execution.log` - Hadoop execution log.

## Execution Status
Successfully executed using Hadoop Streaming with Python Mapper and Reducer. The YARN MapReduce job completed successfully with 2 map tasks and 1 reduce task. All 15 clickstream events were processed and aggregated.
