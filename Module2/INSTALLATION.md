# Installation and Setup Guide - Module 2

Tested using Ubuntu 26.04 LTS on WSL2.

## 1. Java Setup

Check Java:

java -version

Required version: Java 17.

## 2. Hadoop Setup

Check Hadoop:

hadoop version

Required version: Hadoop 3.4.2.

Configure the following environment variables in ~/.bashrc:

export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
export HADOOP_HOME=$HOME/hadoop-3.4.2
export HADOOP_INSTALL=$HADOOP_HOME
export HADOOP_CONF_DIR=$HADOOP_HOME/etc/hadoop
export HADOOP_MAPRED_HOME=$HADOOP_HOME
export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin

Reload configuration:

source ~/.bashrc

## 3. HDFS Configuration

Configure core-site.xml and hdfs-site.xml.

The current single-node configuration uses:

- HDFS address: hdfs://localhost:9000
- Replication factor: 1
- NameNode and DataNode directories under ~/hadoop_data/hdfs/

Check HDFS:

hdfs dfsadmin -report

## 4. Start HDFS Services

If the services are not running, start them:

hdfs --daemon start namenode
hdfs --daemon start datanode

Do not format an already initialized NameNode.

## 5. Start YARN Services

Start ResourceManager:

yarn --daemon start resourcemanager

Start NodeManager:

yarn --daemon start nodemanager

Verify:

jps

yarn node -list

## 6. Verify Hadoop Streaming

Check for the Hadoop Streaming JAR:

find $HADOOP_HOME/share/hadoop/tools/lib -name 'hadoop-streaming-*.jar'

## 7. Execute Module 2 Programs

Program 1:
Navigate to Program1_University_Assignments.

./code/hdfs_operations.sh

Program 2:
Navigate to Program2_Hashtag_Analysis.

./code/run_hashtag_analysis.sh

Telecom CDR Project:
Navigate to Project_Telecom_CDR_Analytics.

./code/run_cdr_pipeline.sh

## 8. Software Requirements

- Ubuntu 26.04 LTS
- Java 17
- Apache Hadoop 3.4.2
- Python 3
- HDFS and YARN
- Hadoop Streaming
