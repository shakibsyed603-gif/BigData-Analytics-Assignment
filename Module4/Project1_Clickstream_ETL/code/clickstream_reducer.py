#!/usr/bin/env python3
import sys

current_key = None
current_count = 0

def display_result(key, count):
    category, value = key.split("\t", 1)

    # Count each distinct user and session only once
    if category in ("USER", "SESSION"):
        count = 1

    print(f"{category}\t{value}\t{count}")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split("\t")
    if len(parts) != 3:
        continue

    category, value, count = parts
    key = f"{category}\t{value}"

    try:
        count = int(count)
    except ValueError:
        continue

    if current_key == key:
        current_count += count
    else:
        if current_key is not None:
            display_result(current_key, current_count)

        current_key = key
        current_count = count

if current_key is not None:
    display_result(current_key, current_count)
