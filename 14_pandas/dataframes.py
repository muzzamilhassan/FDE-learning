"""TOPIC: DataFrames - Loading and Exploring Data
=====================================================================
SCENARIO
--------
You just joined the data team at a cafe chain. The app exports every
order to a CSV, and your first job is to open that file and actually
look at what is inside.

TOPIC
-----
- A DataFrame is a table. Build one from a dict of lists, or read a
  CSV file with pd.read_csv.
- df["col"] grabs one column (a Series). df[["a", "b"]] grabs a small
  table -- the inner brackets make a list of columns.
- Look before you think: .head() shows rows, .info() shows column
  types, .describe() shows quick stats.
- Gotcha: to combine two filters use & with parentheses around each
  condition -- the plain word `and` crashes.

QUESTIONS
---------
Q1. (predict) Using df from the examples, what do these print?
        print(type(df["drink"]).__name__)
        print(type(df[["drink"]]).__name__)
Q2. (bug spot) This line raises an error. What is wrong with it?
        df[(df["price"] > 4.5) and (df["size"] == "L")]
Q3. (write code) Print the large (size "L") orders that took at most
    6 minutes, showing only drink, price and minutes.

Run: python 14_pandas/dataframes.py
Answers: answers/14_pandas.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

from pathlib import Path
import shutil

import pandas as pd

# A DataFrame is a table: each dict key becomes a column name.
drinks = pd.DataFrame({"drink": ["latte", "mocha"],
                       "price": [4.50, 5.50]})
print(drinks)

# Real data arrives as CSV files. Save a tiny one, then read it back.
orders = pd.DataFrame({
    "drink": ["latte", "espresso", "latte", "mocha", "espresso", "latte"],
    "size": ["M", "L", "L", "S", "M", "L"],
    "price": [4.50, 3.00, 5.00, 2.50, 2.50, 5.50],
    "minutes": [4, 6, 5, 1, 2, 7],
})
demo_dir = Path(__file__).parent / "demo_data"
demo_dir.mkdir(exist_ok=True)
csv_path = demo_dir / "cafe_orders.csv"
orders.to_csv(csv_path, index=False)   # no extra numbering column
df = pd.read_csv(csv_path)             # the usual first line of a script
print(df)

# The first look: a few rows, the column types, then quick stats.
print(df.head(3))
df.info()
print(df.describe())

# One column is a Series. A list of columns is a DataFrame.
print(type(df["drink"]).__name__)             # Series
print(type(df[["drink", "price"]]).__name__)  # DataFrame

# A comparison makes True/False values; df[mask] keeps the True rows.
pricey = df["price"] > 4.0
print(df[pricey])

# & keeps rows where BOTH are True, | where EITHER is True.
slow = df["minutes"] >= 5
print(df[pricey & slow])
print(df[pricey | slow])

# Written in one line, each condition keeps its own parentheses.
print(df[(df["price"] > 4.0) & (df["minutes"] >= 5)])

# value_counts: how often does each value appear?
print(df["size"].value_counts())

# Clean up the tiny demo folder this lesson created.
shutil.rmtree(demo_dir)
