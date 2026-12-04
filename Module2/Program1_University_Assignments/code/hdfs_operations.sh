#!/bin/bash
set -euo pipefail

HDFS_BASE="/user/$(whoami)/university_assignments"

echo "======================================"
echo "UNIVERSITY ASSIGNMENTS - HDFS PRACTICAL"
echo "======================================"

# Prepare a clean demonstration directory
if hdfs dfs -test -e "$HDFS_BASE"; then
    hdfs dfs -rm -r -f "$HDFS_BASE"
fi

# 1. Create department directories
echo -e "\n1. CREATING DIRECTORIES"

hdfs dfs -mkdir -p "$HDFS_BASE/CSE"
hdfs dfs -mkdir -p "$HDFS_BASE/ISE"
hdfs dfs -mkdir -p "$HDFS_BASE/ECE"

# 2. Upload assignment files
echo -e "\n2. UPLOADING FILES"

hdfs dfs -put input/CSE_assignment.txt "$HDFS_BASE/CSE/"
hdfs dfs -put input/ISE_assignment.txt "$HDFS_BASE/ISE/"
hdfs dfs -put input/ECE_assignment.txt "$HDFS_BASE/ECE/"
hdfs dfs -put input/temporary_draft.txt "$HDFS_BASE/ECE/"

# 3. List files
echo -e "\n3. LISTING HDFS FILES"

hdfs dfs -ls -R "$HDFS_BASE"

# 4. Rename an assignment
echo -e "\n4. RENAMING ISE ASSIGNMENT"

hdfs dfs -mv \
"$HDFS_BASE/ISE/ISE_assignment.txt" \
"$HDFS_BASE/ISE/ISE_assignment_reviewed.txt"

# 5. Delete temporary draft
echo -e "\n5. DELETING TEMPORARY FILE"

hdfs dfs -rm "$HDFS_BASE/ECE/temporary_draft.txt"

# 6. Download CSE assignment
echo -e "\n6. DOWNLOADING CSE ASSIGNMENT"

rm -f output/CSE_assignment.txt

hdfs dfs -get "$HDFS_BASE/CSE/CSE_assignment.txt" output/

echo -e "\n7. DOWNLOADED FILE CONTENT"

cat output/CSE_assignment.txt

echo -e "\nHDFS PRACTICAL COMPLETED SUCCESSFULLY"
