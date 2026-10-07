"""TOPIC: CSV Files
=====================================================================
SCENARIO
--------
A small shop tracks sales in a CSV sheet: item, quantity, price.
You write a script that saves new sales and adds up the day's
total by reading the file back row by row.

TOPIC
-----
- The csv module reads and writes rows safely - it handles commas
  and quotes inside values for you.
- csv.DictWriter needs fieldnames= and a writeheader() call first.
- csv.DictReader turns each row into a dict keyed by the header.
- Gotcha: every value comes back as a STRING - convert with int()
  or float() before any maths.

QUESTIONS
---------
Q1. (predict) rows.csv contains "item,price" then "pen,3". What
    does this print?
        with open("rows.csv", newline="") as f:
            row = next(csv.DictReader(f))
            print(row["item"], type(row["price"]).__name__)

Q2. (bug spot) The writer forgot one line, so DictReader later
    uses "pen" as a column NAME and loses a row. What line?
        with open("sales.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["item", "price"])
            writer.writerow({"item": "pen", "price": "3"})

Q3. (write code) Read sales.csv (columns: item, qty, price) and
    print the day's total, where each row adds qty * price.

Run: python 08_files/csv_files.py
Answers: answers/08_files.py
=====================================================================
"""

import csv
import shutil
from pathlib import Path

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# A tiny demo folder that cleans up after itself
DEMO_DIR = Path(__file__).parent / "demo_files"

try:
    if DEMO_DIR.exists():
        shutil.rmtree(DEMO_DIR)      # fresh start so runs are identical
    DEMO_DIR.mkdir()

    sales_file = DEMO_DIR / "sales.csv"
    rows = [
        {"item": "pen", "qty": "3", "price": "1.50"},
        {"item": "notebook", "qty": "2", "price": "4.00"},
    ]

    # newline="" is the csv rule: it stops doubled blank rows
    with open(sales_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["item", "qty", "price"])
        writer.writeheader()         # first row, built from fieldnames
        writer.writerows(rows)

    print("--- raw file ---")
    print(sales_file.read_text())

    # DictReader uses the header row as the keys of each row dict
    total = 0.0
    with open(sales_file, "r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            # values are strings, so convert before maths
            total += int(row["qty"]) * float(row["price"])
            print(f"{row['item']}: {row['qty']} x {row['price']}")
    print(f"Total: {total:.2f}")

finally:
    if DEMO_DIR.exists():
        shutil.rmtree(DEMO_DIR)      # leave no demo files behind
