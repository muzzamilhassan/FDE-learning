"""
Answers for 14_pandas - try the questions first!
"""

import pandas as pd

# ------------------------------------------------------------------
# dataframes.py
# ------------------------------------------------------------------

# (the same 6-row cafe dataset as the lesson)
df = pd.DataFrame({
    "drink": ["latte", "espresso", "latte", "mocha", "espresso", "latte"],
    "size": ["M", "L", "L", "S", "M", "L"],
    "price": [4.50, 3.00, 5.00, 2.50, 2.50, 5.50],
    "minutes": [4, 6, 5, 1, 2, 7],
})

# Q1: "Series" then "DataFrame". One bracket pair asks for ONE
#     column; the inner [...] is a LIST of columns, so even a
#     one-name list builds a table.
print("Q1:", type(df["drink"]).__name__, "then",
      type(df[["drink"]]).__name__)         # -> Series then DataFrame

# Q2: `and` asks "is this whole Series true?", which pandas refuses
#     to guess, so it raises ValueError. Use the element-wise &
#     and keep parentheses around each condition.
try:
    df[(df["price"] > 4.5) and (df["size"] == "L")]
except ValueError as err:
    print("Q2:", type(err).__name__)        # -> ValueError

both = df[(df["price"] > 4.5) & (df["size"] == "L")]
print("Q2 with & works, rows:", len(both))  # -> 2

# Q3: build the mask, then show the three asked-for columns.
large_and_quick = df[(df["size"] == "L") & (df["minutes"] <= 6)]
print("Q3:")
print(large_and_quick[["drink", "price", "minutes"]])

# ------------------------------------------------------------------
# data_wrangling.py
# ------------------------------------------------------------------

# Q1: isna() makes a True/False table and sum() counts the True
#     values down each column: a has 1 gap, b has 2.
messy = pd.DataFrame({"a": [1, None], "b": [None, None]})
print("Q1:")
print(messy.isna().sum())                   # -> a: 1, b: 2

# Q2: fillna() returns a NEW Series; the original column is never
#     touched. Assign the result back to keep it.
gappy = pd.DataFrame({"minutes": [4.0, None, 6.0]})
gappy["minutes"].fillna(0)                  # the bug: result thrown away
print("Q2 before fix, gaps:", gappy["minutes"].isna().sum())   # -> 1
gappy["minutes"] = gappy["minutes"].fillna(0)
print("Q2 after fix, gaps: ", gappy["minutes"].isna().sum())   # -> 0

# Q3: rebuild the cleaned lesson table, then average revenue per
#     size and sort biggest first.
df = pd.DataFrame({
    "size": ["M", "L", "S", "M", "M"],
    "qty": [2, 1, 1, 1, 1],
    "price": [4.5, 5.0, 2.5, 2.5, 4.5],
})
df["revenue"] = df["qty"] * df["price"]
averages = df.groupby("size")["revenue"].mean()
print("Q3:")
print(averages.sort_values(ascending=False))   # -> M, then L, then S

# ------------------------------------------------------------------
# Run: python answers/14_pandas.py
# ------------------------------------------------------------------
