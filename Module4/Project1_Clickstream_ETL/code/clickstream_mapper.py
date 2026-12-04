#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    if len(row) != 7:
        continue

    event_id, user_id, session_id, timestamp, page, event_type, device = row

    if event_id == "event_id":
        continue

    if not all([event_id, user_id, session_id, timestamp, page, event_type, device]):
        continue

    if event_type not in ("page_view", "click"):
        continue

    if event_type == "page_view":
        print(f"PAGE\t{page}\t1")

    print(f"DEVICE\t{device}\t1")
    print(f"EVENT\t{event_type}\t1")
    print(f"USER\t{user_id}\t1")
    print(f"SESSION\t{session_id}\t1")
