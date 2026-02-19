import csv
import os

PRAY_TIME = "subuh"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, f"data/notification-for-pray-{PRAY_TIME}-merged.csv")

# File 1 has no number suffix, files 2-12 have number suffix
FILES = [os.path.join(BASE_DIR, f"original_data/{PRAY_TIME}/notification-for-pray-{PRAY_TIME}-{i}.csv") for i in range(1, 13)]

print(FILES)

all_rows = []

for filepath in FILES:
    filename = os.path.basename(filepath)
    if not os.path.exists(filepath):
        print(f"[SKIP] {filename} not found")
        continue

    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)

        # Skip header row (first row) since we only need one header
        header = rows[0] if rows else None
        data_rows = rows[1:] if len(rows) > 1 else rows

        # For files without a header row, take all rows
        if header and header[0].strip().lower() == "title":
            all_rows.extend(data_rows)
        else:
            all_rows.extend(rows)

    print(f"[OK] {filename} - {len(data_rows)} entries")

# Write merged file with single header
with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["title", " body"])
    writer.writerows(all_rows)

print(f"\nMerged {len(all_rows)} entries into {os.path.basename(OUTPUT_FILE)}")
