"""TOPIC: Data Wrangling - From Messy Export to Report
=====================================================================
SCENARIO
--------
The app team sends over their "final" sales export. Of course it is
messy: cryptic column names and empty cells where the logging
hiccuped. Clean it up and hand back a per-drink revenue report.

TOPIC
-----
- Look before you clean: df.isna().sum() counts missing values per
  column.
- rename() gives columns friendly names, dropna() removes broken
  rows, fillna() fills gaps with a sensible value.
- df["revenue"] = df["qty"] * df["price"] builds a new column from
  the others; groupby().agg() then summarises it per group.
- Gotcha: these all return a NEW table -- assign the result back
  (df = df.dropna(...)) or nothing changes.

QUESTIONS
---------
Q1. (predict) What does this print?
        messy = pd.DataFrame({"a": [1, None], "b": [None, None]})
        print(messy.isna().sum())
Q2. (bug spot) This runs without an error, but the gaps are still
    there afterwards. What is missing?
        df["minutes"].fillna(0)
Q3. (write code) Using df from the examples (it has a revenue
    column), print the average revenue per cup size, biggest first.

Run: python 14_pandas/data_wrangling.py
Answers: answers/14_pandas.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

from pathlib import Path
import shutil

import pandas as pd

# The "messy export": cryptic names, and empty cells come back as NaN.
raw = pd.DataFrame({
    "item": ["latte", "latte", "espresso", "mocha", "espresso", "latte"],
    "cup_size": ["M", "L", "S", "L", "M", "M"],
    "qty": [2, 1, 1, 2, 1, 1],
    "unit_price": [4.5, 5.0, 2.5, None, 2.5, 4.5],
    "prep_min": [4, None, 2, 7, 3, 6],
})
demo_dir = Path(__file__).parent / "demo_data"
demo_dir.mkdir(exist_ok=True)
raw_path = demo_dir / "app_export.csv"
raw.to_csv(raw_path, index=False)
df = pd.read_csv(raw_path)
print(df)

# Step 1: look before you clean -- missing count per column.
print(df.isna().sum())

# Step 2: friendly column names.
df = df.rename(columns={"cup_size": "size", "unit_price": "price",
                        "prep_min": "minutes"})

# Step 3: a row with no price can never become revenue -- drop it.
df = df.dropna(subset=["price"])

# Missing minutes are less serious: guess them with the median.
df["minutes"] = df["minutes"].fillna(df["minutes"].median())

# Step 4: a new column -- the maths runs on whole columns at once.
df["revenue"] = df["qty"] * df["price"]
print(df)

# Step 5: one summary row per drink, with named outputs.
report = df.groupby("item").agg(
    orders=("item", "count"),
    cups=("qty", "sum"),
    revenue=("revenue", "sum"),
)
print(report)

# Sort by revenue, biggest first. Lists of keys sort by several.
report = report.sort_values("revenue", ascending=False)
print(report)
by_size = df.sort_values(["size", "revenue"], ascending=[True, False])
print(by_size[["size", "item", "revenue"]])

# Step 6: save the report. The drink names are stuck in the index,
# so reset_index() must free them into a real column first.
out_path = demo_dir / "drink_report.csv"
report.reset_index().to_csv(out_path, index=False)
print(pd.read_csv(out_path))

# Clean up the tiny demo folder this lesson created.
shutil.rmtree(demo_dir)
