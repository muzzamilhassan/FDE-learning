"""
Answers for 08_files - try the questions first!
"""

import csv
import json
import tempfile
from pathlib import Path

# Every answer that touches disk uses a temp folder that deletes
# itself, so running this file again is always safe.

# ------------------------------------------------------------------
# text_files.py
# ------------------------------------------------------------------

# Q1: "hithere" - write() sends exactly the characters you give it
#     and never adds newlines; you must put "\n" in yourself.
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "out.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write("hi")
        f.write("there")
    with open(out, "r", encoding="utf-8") as f:
        print("text Q1:", repr(f.read()))      # 'hithere'

# Q2: just "end". Opening with "w" again WIPES the file, so "start"
#     was thrown away. The fix is "a" (append) for the second open.
with tempfile.TemporaryDirectory() as tmp:
    log = Path(tmp) / "log.txt"
    with open(log, "w", encoding="utf-8") as f:
        f.write("start")
    with open(log, "a", encoding="utf-8") as f:    # fix: "a" not "w"
        f.write("end")
    print("text Q2:", log.read_text())             # startend

# Q3: "a" appends AND creates the file if it is missing.
with tempfile.TemporaryDirectory() as tmp:
    journal = Path(tmp) / "journal.txt"
    with open(journal, "a", encoding="utf-8") as f:
        f.write("Done for today\n")
    with open(journal, "r", encoding="utf-8") as f:
        print("text Q3:", f.read().strip())        # Done for today

# ------------------------------------------------------------------
# json_files.py
# ------------------------------------------------------------------

# Q1: {"ok": true, "count": 2, "tags": null} - True becomes true and
#     None becomes null automatically.
print("json Q1:", json.dumps({"ok": True, "count": 2, "tags": None}))

# Q2: JSON keys are ALWAYS strings, so the int key 1 came back as
#     "1". loaded["1"] works (or use string keys from the start).
loaded = json.loads(json.dumps({1: "one"}))
print("json Q2:", loaded["1"])                     # one

# Q3: dump writes straight into a file; load reads it back.
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "settings.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"theme": "dark", "volume": 80}, f, indent=2)
    with open(path, "r", encoding="utf-8") as f:
        settings = json.load(f)
    print("json Q3 theme:", settings["theme"])     # dark

# ------------------------------------------------------------------
# csv_files.py
# ------------------------------------------------------------------

# Q1: "pen str" - DictReader gives dicts, but every value is a
#     STRING, so convert with int()/float() before maths.
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "rows.csv"
    path.write_text("item,price\npen,3\n", encoding="utf-8")
    with open(path, newline="", encoding="utf-8") as f:
        row = next(csv.DictReader(f))
        print("csv Q1:", row["item"], type(row["price"]).__name__)  # pen str

# Q2: writeheader() was never called, so the file starts with the
#     data row and DictReader uses "pen" as a column name.
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "fixed.csv"
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["item", "price"])
        writer.writeheader()               # the missing line
        writer.writerow({"item": "pen", "price": "3"})
    print("csv Q2:", path.read_text().strip().replace("\n", " / "))
    # item,price / pen,3

# Q3: loop the rows, convert each field, add up qty * price.
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "sales.csv"
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["item", "qty", "price"])
        writer.writeheader()
        writer.writerows([
            {"item": "pen", "qty": "3", "price": "1.50"},
            {"item": "notebook", "qty": "2", "price": "4.00"},
        ])
    total = 0.0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            total += int(row["qty"]) * float(row["price"])
    print(f"csv Q3 total: {total:.2f}")    # 12.50

# ------------------------------------------------------------------
# Run: python answers/08_files.py
# ------------------------------------------------------------------
