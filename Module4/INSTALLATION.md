# Module 4 – Installation and Configuration Guide

## 1. Introduction

This document explains the software requirements and installation setup used to execute Module 4 programs and projects.

The environment was configured using Ubuntu 26.04 LTS on Windows Subsystem for Linux 2 (WSL2).

## 2. System Requirements

- Windows 11
- Ubuntu 26.04 LTS on WSL2
- Java JDK 17
- Apache Hadoop 3.4.2
- Apache Hive 4.1.0
- Apache Pig 0.18.0
- Python 3

## 3. Verify Java Installation

Check the installed Java version:

```bash
java -version
```

Check the Java compiler:

```bash
javac -version
```

Java 17 was used to run Hadoop, Hive, and Pig in this environment.

## 4. Verify Hadoop Installation

Check the Hadoop version:

```bash
hadoop version
```

Check the HDFS configuration:

```bash
hdfs getconf -confKey fs.defaultFS
```

The configured HDFS address is:

```text
hdfs://localhost:9000
```

## 5. Start Hadoop Services

Start the HDFS services:

```bash
start-dfs.sh
```

Start YARN services:

```bash
start-yarn.sh
```

Verify the running Java processes:

```bash
jps
```

The Hadoop environment should include the NameNode, DataNode, ResourceManager, and NodeManager processes.

## 6. Apache Hive Installation

Apache Hive 4.1.0 was installed in the following directory:

```text
~/bigdata-tools/apache-hive-4.1.0-bin
```

The Hive environment was configured to use Java 17 and the existing Hadoop installation.

Verify the Hive version:

```bash
hive --version
```

The Derby metastore schema was initialized using:

```bash
schematool -dbType derby -initSchema
```

HiveServer2 was configured to run on port 10000.

## 7. Start HiveServer2

Open a separate Ubuntu terminal and execute:

```bash
hiveserver2
```

Keep the terminal running while using Hive.

Open another Ubuntu terminal and connect using Beeline:

```bash
beeline -u jdbc:hive2://localhost:10000/default
```

To verify the connection, execute:

```sql
SHOW DATABASES;
```

Exit Beeline:

```sql
!quit
```

## 8. Apache Pig Installation

Apache Pig 0.18.0 was installed in:

```text
~/bigdata-tools/pig-0.18.0
```

Pig was configured to work with the installed Hadoop environment.

Verify the Pig version:

```bash
pig -version
```

To execute a Pig script using Hadoop MapReduce:

```bash
pig -x mapreduce path/to/script.pig
```

## 9. Python Environment

Python was used for Hadoop Streaming mapper and reducer programs in the Clickstream ETL project.

Verify Python:

```bash
python3 --version
```

## 10. Execution Environment

The following tools and services were used across Module 4:

| Component | Version / Configuration |
|---|---|
| Operating System | Ubuntu 26.04 LTS (WSL2) |
| Java | 17 |
| Hadoop | 3.4.2 |
| Hive | 4.1.0 |
| Pig | 0.18.0 |
| HDFS | localhost:9000 |
| HiveServer2 | localhost:10000 |
| Processing Engine | Hadoop MapReduce |
| Programming Language | Python |

## 11. Important Notes

- Start Hadoop services before executing Hadoop, Hive, or Pig jobs.
- Keep HiveServer2 running in a separate terminal when using Beeline.
- Hive queries in this module were executed using the MapReduce execution engine.
- The Hive and Hadoop versions were tested together in this environment; compatibility may vary in other setups.
- HDFS input files must be uploaded before executing programs that read from HDFS.
- Hive's `LOAD DATA INPATH` command moves files from the HDFS staging directory into Hive table storage. Re-execution may require uploading the input files again.

## 12. Conclusion

The installation and configuration of Java, Hadoop, Hive, Pig, and Python provided the environment required to successfully execute all Module 4 programs and projects.

**Installation Status: Successfully Configured and Tested**
