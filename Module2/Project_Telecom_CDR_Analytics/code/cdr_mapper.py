#!/usr/bin/env python3
import sys
import csv

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    try:
        fields = next(csv.reader([line]))

        if len(fields) != 7:
            continue

        tower_id = fields[2].strip()
        call_status = fields[6].strip().upper()

        if call_status == "DROPPED":
            print(f"{tower_id}\t1")

    except (ValueError, csv.Error):
        continue
