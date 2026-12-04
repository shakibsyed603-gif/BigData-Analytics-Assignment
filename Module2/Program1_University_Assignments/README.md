# Program 1: University Assignments using HDFS

## Objective
To demonstrate storing and managing university assignment files using Hadoop Distributed File System (HDFS).

## Technologies
- Hadoop 3.4.2
- Java 17
- Ubuntu 26.04 LTS

## HDFS Operations
1. mkdir - Create department directories.
2. put - Upload assignment files.
3. ls - List HDFS files and directories.
4. mv - Rename an assignment file.
5. rm - Delete a temporary assignment.
6. get - Download an assignment from HDFS.

## Input Files
- CSE_assignment.txt
- ISE_assignment.txt
- ECE_assignment.txt
- temporary_draft.txt

## Execution
Run the following commands:

chmod +x code/hdfs_operations.sh
./code/hdfs_operations.sh

## Output
Execution results are saved in output/program1_output.txt.

The downloaded CSE assignment is saved in output/CSE_assignment.txt.

## Conclusion
The practical demonstrates basic HDFS file management operations used for storing and retrieving university assignments.
